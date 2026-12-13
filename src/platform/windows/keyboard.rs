use crate::keyboard::UnicodePacket;
use rdev::{Event, EventType};
use winapi::um::winuser::VK_PACKET;

pub(crate) fn is_unicode_packet(event: &Event) -> bool {
    rdev::is_unicode_packet_enabled() && event.platform_code == VK_PACKET as u32
}

pub(crate) fn is_injected_scan_code(event: &Event) -> bool {
    event.extra_data == enigo::ENIGO_INPUT_EXTRA_VALUE
        && event.platform_code != VK_PACKET as u32
        && ((1..=0xff).contains(&event.position_code)
            || (0xe001..=0xe0ff).contains(&event.position_code))
}

pub(crate) fn handle_unicode_packet(event: &Event, decoder: &mut UnicodePacket) -> bool {
    const ERROR_LOG_INTERVAL: std::time::Duration = std::time::Duration::from_secs(1);
    if !rdev::is_unicode_packet_enabled() {
        return false;
    }
    // Tab/Enter use the current session, which can change before the grab owner.
    // Use the same session snapshot for permissions and sending the packet text.
    #[cfg(feature = "flutter")]
    let Some(session) = crate::flutter::get_cur_session() else {
        *decoder = Default::default();
        return false;
    };
    #[cfg(feature = "flutter")]
    if !*session.server_keyboard_enabled.read().unwrap() || session.lc.read().unwrap().view_only.v {
        *decoder = Default::default();
        return false;
    }
    if matches!(event.event_type, EventType::KeyPress(_)) {
        match decoder.decode(event.position_code) {
            Ok(Some(key_event)) => {
                #[cfg(feature = "flutter")]
                session.send_key_event(&key_event);
                #[cfg(not(feature = "flutter"))]
                crate::keyboard::send_key_event(&key_event);
            }
            Ok(None) => {}
            Err(err) => {
                hbb_common::throttled_log!(ERROR_LOG_INTERVAL, warn, "{err}");
            }
        }
    }
    true
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn only_tagged_physical_keys_keep_the_scan_code() {
        let mut event = Event {
            event_type: EventType::KeyPress(rdev::Key::KeyA),
            time: std::time::SystemTime::now(),
            unicode: None,
            platform_code: u32::from(b'A'),
            position_code: 0x1e,
            usb_hid: 0,
            extra_data: enigo::ENIGO_INPUT_EXTRA_VALUE,
        };
        assert!(is_injected_scan_code(&event));
        event.event_type = EventType::KeyRelease(rdev::Key::ControlRight);
        event.position_code = 0xe01d;
        assert!(is_injected_scan_code(&event));
        event.platform_code = VK_PACKET as u32;
        assert!(!is_injected_scan_code(&event));
        event.platform_code = u32::from(b'A');
        event.position_code = 0x021d;
        assert!(!is_injected_scan_code(&event));
        event.position_code = 0x1e;
        event.extra_data = 0;
        assert!(!is_injected_scan_code(&event));
    }
}
