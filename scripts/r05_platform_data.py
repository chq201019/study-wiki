# -*- coding: utf-8 -*-
"""第2层 R05 多平台硬件速查表 · 无线/网络/协议（Wi-Fi/BLE/Ethernet/Thread/LoRaWAN/MQTT/TLS/Network）元数据。

以 R02 的 61 个平台细分（系列、SDK、文档版本、引脚、命令、错误、来源）为基线，
按 9 大平台组与具体型号支持集生成 8 个主题域的实例、引脚、寄存器/接口、API、错误码、
命令与边界说明。外接模组口径只描述 UART/SPI/SDIO 模组与主控总线，不把外部能力写成片内能力。
核验日期：2026-12-16。
"""
import re
import functools
import r02_platform_data as R2

SUB = R2.SUB
DOMAINS = ["wifi", "ble", "ethernet", "thread", "lorawan", "mqtt", "tls", "network"]
DOMAIN_CN = {
    "wifi": "Wi-Fi/802.11",
    "ble": "BLE/蓝牙低功耗",
    "ethernet": "以太网/LwIP",
    "thread": "Thread/Zigbee/802.15.4",
    "lorawan": "LoRaWAN/Sub-GHz",
    "mqtt": "MQTT/HTTP/应用协议",
    "tls": "TLS/DTLS/安全连接",
    "network": "TCP/UDP/IP/网络调试",
}
DOMAIN_KW = {
    "wifi": "Wi-Fi", "ble": "BLE", "ethernet": "以太网", "thread": "Thread",
    "lorawan": "LoRaWAN", "mqtt": "MQTT", "tls": "TLS", "network": "TCP/UDP",
}

TOPICS = {
    "wifi": [
        "Wi-Fi STA 关联与 DHCP", "Wi-Fi AP 热点与 NAT", "Wi-Fi 信道与 20/40 MHz 带宽",
        "Wi-Fi 发射功率与射频校准", "Wi-Fi 配网（SoftAP/BLE/按键）", "ESP-NOW 点对点",
        "Wi-Fi 漫游与 RSSI 门限", "Wi-Fi 低功耗 Modem-sleep/TWT", "Wi-Fi 天线匹配与净空",
        "Wi-Fi 2.4/5 GHz 频段选择", "Wi-Fi WPA2/WPA3 认证", "Wi-Fi 吞吐测试与 iperf",
        "Wi-Fi 断线重连与状态机", "Wi-Fi 共存（BLE/802.15.4）", "Wi-Fi OTA 下载与校验",
        "Wi-Fi 企业级 802.1X（按支持）",
    ],
    "ble": [
        "BLE 广播与扫描（GAP）", "BLE 连接参数与 MTU", "BLE GATT 服务与特征值",
        "BLE Notify/Indicate 通知", "BLE 配对与绑定", "BLE 安全连接 LE Secure Connections",
        "BLE 2M PHY 与 Coded PHY", "BLE 广播数据格式（AD Structure）", "BLE Beacon/iBeacon",
        "BLE 网关桥接 MQTT", "BLE OTA/DFU", "BLE 低功耗连接间隔", "BLE 天线匹配与净空",
        "BLE 多连接与连接调度", "BLE Mesh/Thread 共存", "BLE 抓包（Sniffer/btmon）",
    ],
    "ethernet": [
        "以太网 RMII/MII 引脚与时钟", "PHY 复位与地址（MDIO）", "PHY 链路协商与自协商",
        "LwIP netif 初始化", "LwIP DHCP 客户端", "LwIP TCP 服务器/客户端",
        "LwIP UDP 与广播", "以太网 DMA 描述符与缓冲", "SPI 以太网 W5500 接线",
        "W5500 Socket 寄存器与中断", "PoE 供电与隔离", "以太网变压器与 RJ45 接线",
        "以太网吞吐与丢包测试", "以太网低功耗/唤醒（按型号）", "MAC 地址与协议栈配置",
        "以太网抓包与 ARP 排错",
    ],
    "thread": [
        "Thread 边界路由器（OTBR）", "Thread 节点角色（Leader/Router/Child）",
        "Thread 网络参数（PAN ID/Channel/Master Key）", "Thread 入网与 Commissioner",
        "Thread UDP/CoAP 通信", "Thread IPv6 地址与 SRP", "Thread 低功耗睡眠终端（SED）",
        "Zigbee 协调器与路由", "Zigbee 应用层 ZCL 簇", "802.15.4 信道与发射功率",
        "802.15.4 帧格式与 ACK", "Matter over Thread 配网", "Thread 与 Wi-Fi 共存",
        "Thread 抓包（802.15.4 Sniffer）", "Thread 安全与密钥轮换", "Thread 边界路由器防火墙/前缀",
    ],
    "lorawan": [
        "LoRaWAN 入网 OTAA/ABP", "LoRaWAN 频段与信道计划", "LoRaWAN 扩频因子 SF/带宽/编码率",
        "LoRaWAN 发送占空比与空中时间", "LoRaWAN ADR 与链路预算", "LoRaWAN 接收窗口 RX1/RX2",
        "LoRaWAN 确认帧 ACK 与重传", "LoRa 天线匹配与净空", "SX1262 SPI 接线与复位",
        "SX1262 寄存器/命令与错误", "LoRa 点对点/中继", "LoRaWAN Class A/B/C 选型",
        "LoRaWAN 网关/ChirpStack 联调", "LoRa 低功耗测量与电池寿命", "LoRa 干扰与信道扫描",
        "LoRaWAN 固件 OTA（按支持）",
    ],
    "mqtt": [
        "MQTT CONNECT 与 Clean Session", "MQTT PUBLISH QoS0/1/2", "MQTT SUBSCRIBE 与主题通配符",
        "MQTT 遗嘱消息与 Retain", "MQTT Keep Alive 与 PINGREQ", "MQTT 断线重连与退避",
        "MQTT over TLS 与 8883", "MQTT 客户端 ID 冲突", "HTTP/HTTPS 请求与 JSON",
        "CoAP 请求/响应与 Observe", "WebSocket 与即时消息", "AT 模组 MQTT 指令",
        "MQTT 网关桥接 BLE/Modbus", "MQTT 主题设计与 QoS 选择", "MQTT 抓包（Wireshark/tshark）",
        "MQTT 吞吐与内存预算",
    ],
    "tls": [
        "TLS 1.2/1.3 握手与证书链", "mbedTLS 客户端配置", "CA 证书与时间校验",
        "SNI 与主机名校验", "双向认证 mTLS 客户端证书", "TLS 会话恢复与内存",
        "DTLS 与 UDP 安全", "PSA Crypto/硬件加密加速（按型号）", "AT 模组 SSL 配置（AT+CIPSSL）",
        "X.509 证书解析与过期", "MQTT over TLS 端口 8883", "HTTPS OTA 签名与防回滚",
        "TLS 抓包与密钥日志", "TLS 内存/栈占用优化", "随机数熵源与 RNG", "安全启动与密钥存储",
    ],
    "network": [
        "TCP 服务器与客户端", "UDP 广播与单播", "DHCP 客户端与租约",
        "DNS 解析与缓存", "ICMP ping 与连通性", "Socket 非阻塞与超时",
        "TCP Keepalive 与重连", "LwIP 内存与 pbuf 调优", "网络抓包 tcpdump/Wireshark",
        "路由与默认网关", "NAT 与端口转发", "防火墙 nftables/iptables",
        "iperf3 吞吐与丢包", "网络命名空间/容器网络", "代理 HTTP_PROXY 与 TLS",
        "弱网/丢包/延迟模拟 tc netem",
    ],
}

EXT_TOPIC_REPL = {
    "wifi": {
        "Wi-Fi AP 热点与 NAT": "模组 SoftAP 与 NAT（若支持）",
        "Wi-Fi 低功耗 Modem-sleep/TWT": "模组低功耗与 GPIO 唤醒",
        "Wi-Fi 吞吐测试与 iperf": "串口/模组吞吐与丢包测试",
        "Wi-Fi 共存（BLE/802.15.4）": "模组共存与供电去耦",
        "Wi-Fi 企业级 802.1X（按支持）": "模组企业级认证支持核对",
        "ESP-NOW 点对点": "AT 透传/模组点对点",
    },
    "ble": {
        "BLE OTA/DFU": "模组固件升级（按型号）",
        "BLE 多连接与连接调度": "模组多连接与串口复用",
        "BLE Mesh/Thread 共存": "BLE 模组与主控协议栈分工",
        "BLE 抓包（Sniffer/btmon）": "串口/空口抓包与日志核对",
    },
    "ethernet": {
        "以太网 RMII/MII 引脚与时钟": "SPI 时钟/片选与中断引脚",
        "PHY 复位与地址（MDIO）": "W5500 复位与 PHY 配置",
        "PHY 链路协商与自协商": "W5500 链路状态与速率配置",
        "LwIP netif 初始化": "LwIP netif 与 W5500 驱动接入",
        "以太网 DMA 描述符与缓冲": "SPI 帧缓冲与 Socket 缓冲分配",
        "以太网低功耗/唤醒（按型号）": "网络待机与唤醒（按主控/模组）",
        "MAC 地址与协议栈配置": "MAC 地址与 W5500 配置",
    },
    "thread": {
        "Thread 边界路由器（OTBR）": "Thread 模组入网与边界路由器对接",
        "Thread 节点角色（Leader/Router/Child）": "Thread 模组角色与 AT 查询",
        "Thread 网络参数（PAN ID/Channel/Master Key）": "Thread 网络参数配置（AT/串口）",
        "Thread 入网与 Commissioner": "Thread 模组入网与 Commissioner 对接",
        "Thread 低功耗睡眠终端（SED）": "模组低功耗与主控休眠",
        "Thread 与 Wi-Fi 共存": "模组共存与供电去耦",
        "Zigbee 协调器与路由": "Zigbee 模组协调器/路由",
        "Thread 抓包（802.15.4 Sniffer）": "串口日志与空口抓包核对",
    },
    "lorawan": {
        "LoRaWAN 固件 OTA（按支持）": "模组固件升级与配置（按型号）",
    },
}

EXT_PREFIX = {
    "wifi": "外接 Wi-Fi 模组（AT/SDIO/SPI）",
    "ble": "外接 BLE 模组（UART AT）",
    "ethernet": "外接以太网控制器（SPI W5500）",
    "thread": "外接 802.15.4/Thread 模组（UART/SPI）",
    "lorawan": "外接 LoRaWAN 模组（SX1262/AT）",
}


def adapt_topic(dom, topic, flags):
    if dom in ("wifi", "ble", "ethernet", "thread", "lorawan") and not flags.get(dom):
        t = topic
        for a, b in EXT_TOPIC_REPL.get(dom, {}).items():
            if t == a:
                t = b
                break
        return f"{EXT_PREFIX[dom]}：{t}"
    return topic


def clean(x):
    return str(x).replace("(xxx)", "(log)").replace("xxx", "示例").strip()


def B(inst, pins, regs, apis, errs, note, cmds=None):
    def L(xs):
        out = []
        for x in xs:
            x = clean(x)
            if x and x not in out:
                out.append(x)
        return out
    return {
        "inst": clean(inst), "pins": L(pins), "regs": L(regs), "apis": L(apis),
        "errs": L(errs), "note": clean(note), "cmds": L(cmds or []),
    }


def dedup(xs, limit=None):
    out = []
    for x in xs:
        x = clean(x)
        if x and x not in out:
            out.append(x)
    return out[:limit] if limit else out


def meta_cmds(meta, extra=(), limit=12):
    return dedup(list(extra) + list(meta.get("commands", [])), limit)


def pick_meta_pins(meta, pattern, extras=(), limit=8):
    out = list(extras)
    for p in list(meta.get("pins", [])) + list(meta.get("modules", [])):
        if re.search(pattern, p) and p not in out:
            out.append(p)
    return dedup(out + list(meta.get("pins", [])), limit)


# ===================================================================== support / variant caps
def _variant_flags(key, variant):
    """返回 (wifi, ble, ethernet, thread, lorawan) 的片内/OS 原生能力布尔值。"""
    g = SUB[key]["group"]
    f = {"wifi": False, "ble": False, "ethernet": False, "thread": False, "lorawan": False}
    v = (variant or "").upper()
    if g == "esp32":
        if key == "esp32-classic":
            f.update(wifi=True, ble=True)
        elif key == "esp32-s2":
            f.update(wifi=True)
        elif key == "esp32-s3":
            f.update(wifi=True, ble=True)
        elif key == "esp32-c3":
            f.update(wifi=True, ble=True)
        elif key == "esp32-c6":
            f.update(wifi=True, ble=True, thread=True)
        elif key == "esp32-others":
            if variant:
                if "P4" in v:
                    pass
                elif "H2" in v:
                    f.update(ble=True, thread=True)
                elif "C2" in v:
                    f.update(wifi=True, ble=True)
                elif "C61" in v:
                    f.update(wifi=True, ble=True)
                elif "C6" in v or "C5" in v:
                    f.update(wifi=True, ble=True, thread=True)
                else:
                    f.update(wifi=True, ble=True, thread=True)
            else:
                f.update(wifi=True, ble=True, thread=True)
        else:
            f.update(wifi=True, ble=True, thread=True)
    elif g == "stm32":
        if key in ("stm32-f2", "stm32-f4", "stm32-f7", "stm32-h5", "stm32-h7", "stm32-mp1"):
            f["ethernet"] = True
        if key == "stm32-wb-wl":
            if variant and "WL" in v:
                f.update(lorawan=True)
            elif variant and "WB" in v:
                f.update(ble=True, thread=True)
            else:
                f.update(ble=True, thread=True, lorawan=True)
        if key == "stm32-cross":
            f.update(ethernet=True)
    elif g == "rp2040-rp2350":
        is_w = bool(re.search(r"PICO(?:\s+\d+)?\s+W\b|PICO\s+WH\b", v))
        if is_w or not variant:
            f.update(wifi=True, ble=True)
        if key == "rp2040-rp2350-cross":
            f.update(wifi=True, ble=True)
    elif g == "nrf":
        f.update(ble=True)
        if key == "nrf53" or key == "nrf54":
            f.update(thread=True)
        elif key == "nrf52":
            if variant and re.search(r"52832|52810", v):
                f["thread"] = False
            else:
                f["thread"] = True
        else:
            f.update(thread=True)
    elif g == "linux-sbc":
        f.update(wifi=True, ble=True, ethernet=True, thread=True, lorawan=True)
    return f


STACK_BY_GROUP = {
    "esp32": "idf", "stm32": "hal", "rp2040-rp2350": "pico", "nrf": "zephyr",
    "avr": "avr", "mcs51": "mcs51", "msp430": "msp430", "linux-sbc": "linux",
    "cross-platform": "cross",
}


@functools.lru_cache(maxsize=None)
def support_for(key, variant=None):
    meta = SUB[key]
    g = meta["group"]
    f = _variant_flags(key, variant)
    tls_native = g in ("esp32", "stm32", "rp2040-rp2350", "nrf", "linux-sbc")
    out = dict(f)
    out["tls_native"] = tls_native
    out["stack"] = STACK_BY_GROUP.get(g, "cross")
    out["group"] = g
    return out


# ===================================================================== 模块接线清单
def modules_for(key, variant=None, flags=None):
    g = SUB[key]["group"]
    f = flags or support_for(key, variant)
    v = variant or ""
    mods = []
    if g == "esp32":
        mm = {
            "esp32-classic": ["ESP32 模组板载天线/IPEX 座（2.4 GHz 50 Ω）", "W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）", "SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）", "ESP-AT 外接模组（UART TX/RX/GND）", "I2C OLED 状态屏（SDA/SCL，3.3V）"],
            "esp32-s2": ["ESP32-S2 模组板载天线（2.4 GHz 50 Ω）", "W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）", "SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）", "ESP-AT 外接模组（UART TX/RX/GND）", "USB-CDC 串口调试（GPIO19/20 保留）"],
            "esp32-s3": ["ESP32-S3 模组板载天线/IPEX 座（2.4 GHz 50 Ω）", "W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）", "SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）", "ESP-AT 外接模组（UART TX/RX/GND）", "I2C OLED 状态屏（SDA/SCL，3.3V）"],
            "esp32-c3": ["ESP32-C3 模组板载天线（2.4 GHz 50 Ω）", "W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）", "SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）", "ESP-AT 外接模组（UART TX/RX/GND）", "I2C OLED 状态屏（SDA/SCL，避让 BOOT）"],
            "esp32-c6": ["ESP32-C6 模组多协议天线（2.4 GHz Wi-Fi/BLE/802.15.4 50 Ω）", "W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）", "SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）", "Thread 边界路由器（Wi-Fi/以太网回程）", "I2C OLED 状态屏（SDA/SCL，3.3V）"],
        }
        mods = mm.get(key, ["ESP32-C2/C5/C61/H2/P4 子型号天线或外接模组（按具体型号 DS）", "W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）", "SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）", "ESP-AT 外接模组（UART TX/RX/GND）", "USB/Ethernet 伴随方案（P4 按具体参考设计）"])
    elif g == "stm32":
        eth = "内置 ETH RMII 接口（REF_CLK/MDIO/MDC/TXD/RXD，按 AF 表）" if f.get("ethernet") else "W5500 SPI 以太网模块（PA5/6/7 + CS/INT）"
        mods = [eth, "ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）", "BLE 透传模组（USART TX/RX + EN/INT）", "SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）", "USB-TTL 调试串口（USART1 PA9/PA10）"]
        if key == "stm32-wb-wl":
            if v and "WL" in v.upper():
                mods = ["STM32WL 内置 SUBGHZ 射频前端与 50 Ω 天线匹配", "W5500 SPI 以太网模块（PA5/6/7 + CS/INT）", "ESP-AT Wi-Fi 模组（USART TX/RX）", "USB-TTL 调试串口（USART1）", "SX1262 外置模组对照（按板级 SPI）"]
            else:
                mods = ["STM32WB 内置 2.4 GHz 射频前端与天线匹配（BLE/802.15.4）", "W5500 SPI 以太网模块（PA5/6/7 + CS/INT）", "ESP-AT Wi-Fi 模组（USART TX/RX）", "SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）", "USB-TTL 调试串口（USART1）"]
    elif g == "rp2040-rp2350":
        wboard = "Pico 2 W" if key == "rp2350" else "Pico W"
        mods = [f"{wboard} 板载 CYW43439 天线（2.4 GHz，非 W 板卡需外接）", "W5500 SPI 以太网模块（GPIO6–9 SPI0 + CS/INT）", "ESP-AT Wi-Fi 模组（UART0 GPIO0/1 或 UART1）", "SX1262 LoRa 模组（SPI0/SPI1 + RESET/BUSY/DIO1）", "I2C OLED 状态屏（GPIO4/5 I2C0）"]
    elif g == "nrf":
        mods = ["nRF 模组板载 2.4 GHz 天线匹配（BLE/802.15.4 按型号）", "W5500 SPI 以太网模块（SPIM + CS/INT）", "ESP-AT Wi-Fi 模组（UARTE TX/RX）", "SX1262 LoRa 模组（SPIM + RESET/BUSY/DIO1）", "NFC 天线（NFC1/NFC2，按型号/参考设计）"]
    elif g == "avr":
        mods = ["ESP-AT Wi-Fi 模组（UART TX/RX，5V→3.3V 电平转换）", "W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）", "BLE 透传模组（UART TX/RX + EN）", "SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）", "5V/3.3V LDO 与电平转换板（独立供电共地）"]
    elif g == "mcs51":
        mods = ["ESP-AT Wi-Fi 模组（UART TX/RX，5V→3.3V 电平转换）", "W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）", "BLE 透传模组（UART TX/RX + EN）", "SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）", "3.3V LDO/电平转换板（独立供电共地）"]
    elif g == "msp430":
        mods = ["ESP-AT Wi-Fi 模组（USCI_A0 TX/RX，3.3V 电平）", "W5500 SPI 以太网模块（USCI_B0 SPI + CS/INT）", "BLE 透传模组（USCI_A0 TX/RX + EN）", "SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）", "3.3V LDO 与 100nF/10uF 去耦"]
    else:
        if key == "rpi":
            mods = ["板载 2.4/5 GHz Wi-Fi 天线与金属屏蔽罩（按板型）", "RJ45 千兆以太网口（Pi 3B+/4B/5 按板型）", "USB BLE 适配器（hci0，按需）", "USB 4G/5G 网卡（wwan0/qmi_wwan）", "USB 802.15.4 协调器或 LoRa 网关（按需）"]
        elif key == "rockchip":
            mods = ["板载 Wi-Fi/BT 模组（按板型与天线 IPEX 座）", "RJ45 千兆以太网口（按板型）", "USB BLE 适配器（hci0，按需）", "USB 4G/5G 网卡（wwan0/qmi_wwan）", "USB 802.15.4 协调器或 LoRa 网关（按需）"]
        elif key == "allwinner":
            mods = ["板载 Wi-Fi/BT 模组或 USB 无线网卡（按板型）", "RJ45 百兆/千兆以太网口（按板型）", "USB BLE 适配器（hci0，按需）", "USB 4G/5G 网卡（wwan0/qmi_wwan）", "USB 802.15.4 协调器或 LoRa 网关（按需）"]
        elif key == "other-sbc":
            mods = ["板载或 USB Wi-Fi/BT 模组（按具体板卡）", "RJ45 以太网口（按具体载板）", "USB BLE 适配器（hci0，按需）", "USB 4G/5G 网卡（wwan0/qmi_wwan）", "USB 802.15.4 协调器或 LoRa 网关（按需）"]
        else:
            mods = ["USB Wi-Fi 网卡（wlan0，按芯片驱动）", "USB BLE 适配器（hci0，BlueZ 支持）", "USB 以太网/4G 网卡（eth0/wwan0，按驱动）", "USB 802.15.4 协调器（otbr-agent）", "USB/串口 LoRa 网关（ChirpStack/AT 模组）"]
    return dedup(mods)


# ===================================================================== 1. ESP32 家族
_ESP_MODEL_INFO = {
    "C2": ("ESP32-C2", "Wi-Fi 4（2.4 GHz）与 BLE 5.0；无 802.15.4；RISC-V 单核"),
    "C5": ("ESP32-C5", "双频 Wi-Fi 6（2.4/5 GHz）、BLE 5.0 与 802.15.4（Thread/Zigbee）；RISC-V"),
    "C61": ("ESP32-C61", "Wi-Fi 6（2.4 GHz）与 BLE 5.3；802.15.4 支持按具体型号 DS 核对（本表不默认启用）；RISC-V"),
    "H2": ("ESP32-H2", "BLE 5.3 与 802.15.4（Thread/Zigbee）；无 Wi-Fi；RISC-V 单核"),
    "P4": ("ESP32-P4", "无内置 Wi-Fi/BLE/802.15.4，需外接伴随芯片或外接模组；含高速外设与按型号 DS 核对的联网接口"),
}


def _esp_model(variant):
    u = (variant or "").upper()
    for k in ("C61", "C5", "C2", "H2", "P4"):
        if k in u:
            return k
    return "C5"


def _esp_build(key, variant, meta, d):
    label = meta["label"]
    sdk0 = meta["sdk"].split(" / ")[0]
    sdkv = meta["sdk"]
    docv = meta["docver"].split(" / ")[0]
    cmds = meta_cmds(meta, ["idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置",
                            "idf.py -p /dev/ttyACM0 monitor", "idf.py size-components"])
    model_tag = label
    support_txt = f"{label} 按具体型号支持 Wi-Fi、BLE、802.15.4、以太网外接与安全协议栈；本页以外接/内置口径与页首 SDK {sdk0} 为准。"
    if key == "esp32-others":
        mk = _esp_model(variant)
        mn, md = _ESP_MODEL_INFO[mk]
        model_tag = f"{mn}（{variant}）" if variant else mn
        support_txt = (f"{mn} 能力口径：{md}；同组其他型号能力不同，禁止把 C2/C5/C61/H2/P4 的射频配置互相套用，"
                       f"具体 GPIO、天线与协议栈选项以 {docv} 和对应 TRM 为准。")
    elif key == "esp32-s2":
        support_txt = "ESP32-S2 内置 2.4 GHz Wi-Fi，但无 Bluetooth/BLE 与 802.15.4；BLE/Thread 主题按外接 UART/SPI 模组口径，不得调用片内蓝牙 API。"
    elif key == "esp32-classic":
        support_txt = "ESP32 classic 内置 2.4 GHz Wi-Fi 与 Bluetooth Classic/BLE 4.2，无 802.15.4；Thread/Zigbee 需外接 802.15.4 模组。"
    elif key == "esp32-s3":
        support_txt = "ESP32-S3 内置 2.4 GHz Wi-Fi 与 BLE 5.0（无 Classic Bluetooth、无 802.15.4）；Thread/Zigbee 需外接 802.15.4 模组。"
    elif key == "esp32-c3":
        support_txt = "ESP32-C3 内置 2.4 GHz Wi-Fi 4 与 BLE 5.0，无 802.15.4；Thread/Zigbee 需外接 802.15.4 模组。"
    elif key == "esp32-c6":
        support_txt = "ESP32-C6 内置 Wi-Fi 6（2.4 GHz）、BLE 5.3 与 IEEE 802.15.4，可直接运行 Thread/Zigbee（OpenThread/esp-zigbee）；Wi-Fi 与 802.15.4 共用 2.4 GHz 射频需分时共存。"
    elif key == "esp32-others":
        support_txt += " 外接模组必须经 UART/SPI/SDIO 总线，不得把外接模组能力写成片内 Wi-Fi/BLE。"
    if key == "esp32-others":
        base_pins = [
            f"{model_tag} ANT/射频引脚（按型号 DS：C2/C5/C61/H2 为 2.4/5 GHz 按型号，P4 无片内射频）",
            "UART0 TX/RX（默认日志/下载，LP/HP GPIO 按具体型号表）",
            "UART1/UART2 或 LP UART（外接模组 TX/RX/GND，按型号复用表）",
            "SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262，按板级分配）",
            "I2C SDA/SCL（4.7k 上拉，按板级分配）",
            "USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留）",
            "SPI Flash 占用引脚（按模组规格书，禁止普通 IO）",
            "strapping/BOOT 与 LP GPIO（按具体型号 DS 表）",
            "3V3/GND（射频突发 10uF+100nF 去耦，独立供电共地）",
        ]
    else:
        base_pins = pick_meta_pins(
            meta,
            r"GPIO|EN|3V3|电源|strapping|USB|Flash|PSRAM|UART|SPI|I2C|RTC|LP|ANT|RF",
            [f"模组 ANT 射频引脚/天线匹配（2.4 GHz 50 Ω，按 {label} 模组规格书）",
             "UART0 TX/RX（默认日志/下载，按封装与 IO_MUX 表）",
             "SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262）",
             "I2C SDA/SCL（4.7k 上拉，按板级分配）",
             "USB D-/D+（按型号保留 USB Serial/JTAG 或 USB-OTG）",
             "strapping/BOOT 引脚（按型号 DS 表，外设不得强拉）",
             "3V3/VDD33 与 GND（射频瞬态需 10uF+100nF 去耦）",
             "EN/CHIP_PU 复位（10k 上拉 + 100nF 对地）"],
            limit=15,
        )
    if key in ("esp32-classic", "esp32-s2", "esp32-s3", "esp32-c3", "esp32-c6"):
        # 使用各型号 R02 的引脚事实并补充射频/联网重点
        base_pins = dedup(list(meta.get("pins", [])[:11]) + base_pins, 16)
    wifi_int = d["wifi"]
    ble_int = d["ble"]
    thread_int = d["thread"]
    at_only = not (wifi_int or ble_int or thread_int)
    common_regs_u = ["UART_CONF0_REG", "UART_CONF1_REG", "UART_CLKDIV_REG", "UART_STATUS_REG",
                     "SPI_CMD_REG", "SPI_USER_REG", "DMA_IN_CONF_REG", "DMA_OUT_CONF_REG",
                     "GPIO_FUNCx_OUT_SEL_CFG_REG", "RTC_CNTL_STATE0_REG", "EFUSE_RD_REG_BASE"]
    if wifi_int:
        w_inst = (f"{label} 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），"
                  f"以 {sdk0} esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；{model_tag} 具体频段与天线按 DS。")
        w_regs = ["WIFI_MAC/BB 控制器（esp_wifi 组件配置 STA/AP 模式）",
                  "PHY 初始化与 RF 校准数据（NVS 命名空间 phy_init）",
                  "eFuse 工厂 MAC 与校准区（EFUSE_RD_REG_BASE）"] + common_regs_u
        w_apis = ["esp_netif_init()", "esp_event_loop_create_default()", "esp_netif_create_default_wifi_sta()",
                  "esp_wifi_init()", "esp_wifi_set_mode()", "esp_wifi_set_config()", "esp_wifi_start()",
                  "esp_wifi_connect()", "esp_wifi_scan_start()", "esp_wifi_set_ps()",
                  "esp_wifi_set_max_tx_power()", "esp_wifi_get_sta_aid()"]
        w_errs = ["ESP_ERR_WIFI_NOT_INIT（未调用 esp_wifi_init）", "ESP_ERR_WIFI_NOT_STARTED（未 esp_wifi_start）",
                  "ESP_ERR_WIFI_MODE（esp_wifi_set_mode 与 netif 不匹配）", "ESP_ERR_WIFI_SSID（SSID 为空或长度越界）",
                  "ESP_ERR_WIFI_PASSWORD（密码格式/WPA 模式不匹配）", "ESP_ERR_WIFI_CONN（AP 未启动或 STA 被踢）",
                  "ESP_ERR_WIFI_TIMEOUT（扫描/连接超时）", "ESP_ERR_WIFI_NVS（phy_init 校准分区读取失败）",
                  "eFuse 校准值缺失导致发射功率与频偏异常", "射频天线净空不足导致 RSSI 低/吞吐下降"]
        if key == "esp32-others":
            freq_txt = "按具体子型号 DS 核对 2.4/5 GHz 支持（C5 支持双频，其余按型号）"
        elif key == "esp32-c6":
            freq_txt = "2.4 GHz Wi-Fi 6"
        else:
            freq_txt = "2.4 GHz"
        w_note = (f"Wi-Fi 使用 {freq_txt} 射频，天线净空 ≥15 mm 并做 50 Ω 匹配；"
                  f"STA 连接前配置 SSID/密码与 WPA2/WPA3 模式，DHCP 由 esp_netif 提供；"
                  f"开启 Modem-sleep 时广播/组播丢包与延迟需用 DTIM 与 wake window 权衡；Wi-Fi 与 BLE/802.15.4 共存按 SDK 共存策略配置。")
        w_cmds = cmds
        wifi = B(w_inst, base_pins, w_regs, w_apis, w_errs, w_note, w_cmds)
    else:
        w_inst = (f"{model_tag} 无内置 Wi-Fi；本页按外接 ESP-AT Wi-Fi 模组经 UART/SPI 扩展，"
                  f"主控只负责 UART 驱动、AT 解析与状态机，禁止链接 esp_wifi 片内组件。")
        w_regs = common_regs_u + ["ESP-AT 模组 UART TX/RX/GND 与 EN/BOOT 接线点", "外部 3.3V LDO 与电平匹配（5V 模组需分压）"]
        w_apis = ["uart_config()", "uart_write_bytes()", "uart_read_bytes()", "uart_flush()", "gpio_config()",
                  "gpio_set_level()", "esp_timer_create()", "esp_timer_start_once()", "AT+CWMODE=1",
                  "AT+CWJAP=\"ssid\",\"password\"", "AT+CIFSR", "AT+CIPSTART=\"TCP\",\"host\",port"]
        w_errs = ["AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容或信号弱）", "AT ERROR（AT 固件命令集不匹配或未回车换行）",
                  "AT+CIPSTART ERROR（目标端口/协议或网络未就绪）", "AT+CIPSEND ERROR（长度超限/未进入透传）",
                  "UART RX 缓冲溢出（未按行解析 +IPD 或任务阻塞）", "ESP-AT 模组欠压复位（射频瞬态电流不足）",
                  "电平不匹配导致串口乱码（5V/3.3V 交叉或未共地）", "固件版本不认识命令（查模组 AT 版本）"]
        w_note = ("外接 Wi-Fi 模组使用 3.3V 供电并保证 500 mA 峰值余量，UART 交叉 TX/RX 并共地，5V 模组接 3.3V 主控必须分压/电平转换；"
                  "Wi-Fi 连接与 TCP/UDP 连接需分开状态机，AT 响应按 CRLF 行解析并保存错误码；"
                  "模组天线净空与 50 Ω 匹配由模组规格书决定，主控仅负责串口协议与重试退避。")
        w_cmds = cmds
        wifi = B(w_inst, base_pins, w_regs, w_apis, w_errs, w_note, w_cmds)
    if ble_int:
        b_inst = (f"{label} 内置 2.4 GHz BLE 控制器（{model_tag}；GAP/GATT、广播/扫描、连接与配对），"
                  f"通过 {sdk0} Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集配置广播/连接参数。")
        b_regs = ["BLE 控制器与 HCI 接口（esp_bt_controller / esp_bluedroid 或 NimBLE）",
                  "2.4 GHz 射频 PHY 校准 NVS 命名空间 phy_init", "eFuse 蓝牙地址与工厂校准区（EFUSE_RD_REG_BASE）",
                  "RTC_CNTL_STATE0_REG", "UART_CONF0_REG", "GPIO_FUNCx_OUT_SEL_CFG_REG",
                  "DMA_OUT_CONF_REG", "SPI_CMD_REG", "HMAC_SET_START_REG"]
        b_apis = ["esp_bt_controller_init()", "esp_bt_controller_enable()", "esp_bluedroid_init()",
                  "esp_bluedroid_enable()", "esp_ble_gap_set_device_name()", "esp_ble_gap_start_advertising()",
                  "esp_ble_gatt_set_local_mtu()", "esp_ble_gatts_app_register()",
                  "esp_ble_gatts_create_service()", "esp_ble_gatts_send_indicate()", "esp_ble_gap_start_scanning()"]
        b_errs = ["ESP_ERR_INVALID_STATE（控制器未 init/enable 就注册 GAP/GATT）", "ESP_ERR_NO_MEM（GATT 表或连接对象不足）",
                  "ESP_FAIL（广播参数或设备名超长）", "ESP_GATT_ERROR（特征值权限/句柄未创建）",
                  "BLE 连接频繁断开（连接间隔/MTU/射频共存或供电跌落）", "广播不可见（未设置可连接/可发现标志）",
                  "配对失败（IO 能力/密钥分发/绑定信息不匹配）", "BLE 吞吐低（MTU 未协商或通知未开启）",
                  "与 Wi-Fi 同时工作时吞吐下降（2.4 GHz 共存分时）"]
        b_note = ("BLE 广播间隔 20–100 ms 常为发现速度与功耗折中；连接参数（min/max interval、latency、timeout）需满足对端规范并避免 Android/iOS 拒绝；"
                  "GATT 服务/特征值由 16-bit UUID 或 128-bit UUID 定义，Notify 需 CCCD 订阅且 MTU 协商后按有效负载分包；"
                  "配对优先 LE Secure Connections，调试阶段可用 Just Works 但量产需绑定与密钥存储；2.4 GHz 天线与 Wi-Fi 共用时按 SDK 共存接口分配。")
        ble = B(b_inst, base_pins, b_regs, b_apis, b_errs, b_note, cmds)
    else:
        b_inst = (f"{model_tag} 无内置 BLE，本页按外接 BLE 串口 AT 模组口径，"
                  f"主控经 UART 发送 AT 指令并解析事件，不调用 esp_bt 控制器。")
        b_regs = common_regs_u[:8] + ["BLE AT 模组 UART TX/RX/GND 与 EN/STATE 接线点"]
        b_apis = ["uart_config()", "uart_write_bytes()", "uart_read_bytes()", "gpio_config()", "gpio_get_level()",
                  "AT+BLEINIT", "AT+BLEADVSTART", "AT+BLEADVSTOP", "AT+BLEGATTSSRVCRE", "AT+BLEGATTSNTFY"]
        b_errs = ["BLE 模组返回 ERROR（AT 固件命令集/波特率不匹配）", "模组 BUSY（上一条 AT 未完成或未等待 OK）",
                  "广播停止（未设置广播数据或连接后未重新开启）", "串口 RX 缓冲溢出（未解析 > 提示与事件）",
                  "模组供电不足导致反复重启（3.3V 峰值电流）", "TX/RX 接反或未共地导致 AT 无响应",
                  "配对失败（模组 IO 能力与手机端不匹配）", "与 Wi-Fi 模组同频干扰（2.4 GHz 共存）"]
        b_note = ("外接 BLE 模组使用 3.3V 供电与 UART TX/RX 交叉接线，AT 指令以 CRLF 结尾并等待 OK/ERROR；"
                  "广播、连接、GATT 通知由模组协议栈完成，主控需保存连接状态并在断线后重开广播；"
                  "广播间隔与连接参数由模组 AT 参数设置，量产应关闭未用调试透传并启用配对/绑定，避免裸透传泄露数据。")
        ble = B(b_inst, base_pins, b_regs, b_apis, b_errs, b_note, cmds)
    if thread_int:
        t_inst = (f"{label} 内置 IEEE 802.15.4 2.4 GHz 射频（{model_tag}），可运行 OpenThread（Thread）或 Zigbee 协议栈；"
                  f"{sdk0} 提供 esp_openthread 与 802.15.4 驱动，Wi-Fi/BLE 与 802.15.4 共用 2.4 GHz 射频需分时共存。")
        t_regs = ["IEEE 802.15.4 MAC/PHY 控制器与 2.4 GHz 射频仲裁",
                  "OpenThread 实例、NVM 设置分区（otPlatSettings）与 Thread 网络参数",
                  "eFuse 工厂 MAC/射频校准区（EFUSE_RD_REG_BASE）",
                  "RTC_CNTL_STATE0_REG", "UART_CONF0_REG", "SPI_CMD_REG", "DMA_OUT_CONF_REG",
                  "GPIO_FUNCx_OUT_SEL_CFG_REG", "HMAC_SET_START_REG"]
        t_apis = ["esp_openthread_init()", "esp_openthread_netif_init()", "esp_openthread_launch_mainloop()",
                  "esp_openthread_start()", "esp_openthread_get_instance()", "otIp6SetEnabled()",
                  "otThreadSetEnabled()", "otThreadStart()", "otUdpOpen()", "otUdpSend()", "otJoinerStart()"]
        t_errs = ["ESP_ERR_INVALID_STATE（OpenThread 未初始化或 netif 未启动）", "ESP_ERR_NO_MEM（OpenThread 任务/缓冲不足）",
                  "OT_ERROR_INVALID_STATE（Thread 接口未启用）", "OT_ERROR_NO_BUFS（IPv6/UDP 缓冲耗尽）",
                  "OT_ERROR_CHANNEL_ACCESS_FAILURE（信道忙/干扰）", "Thread 节点无法入网（Master Key/PAN ID/Channel 不匹配）",
                  "边界路由器前缀未下发（OTBR 未配置 NAT64/SLAAC）", "协调器/节点重启后角色丢失（NVM 未保存）",
                  "Wi-Fi 与 802.15.4 共存丢包（射频仲裁与信道拥塞）"]
        t_note = ("Thread 基于 IEEE 802.15.4 2.4 GHz 信道（11–26 对应 2405–2480 MHz，按地区法规选择），节点分 Leader/Router/Child/SED；"
                  "入网需匹配 PAN ID、Extended PAN ID、Channel 与 Master Key，边界路由器通过 Wi-Fi/以太网回程并下发 IPv6 前缀；"
                  "低功耗 SED 通过轮询父节点睡眠，广播/组播需节流；与 Wi-Fi 共用射频时固定信道错开并评估共存吞吐。")
        thread = B(t_inst, base_pins, t_regs, t_apis, t_errs, t_note, cmds)
    else:
        t_inst = (f"{model_tag} 无内置 IEEE 802.15.4，本页按外接 802.15.4/Thread 模组经 UART/SPI 扩展；"
                  f"不得直接调用片内 802.15.4 驱动。")
        t_regs = common_regs_u[:8] + ["外接 802.15.4 模组 UART TX/RX/GND、EN 与 RESET 接线点"]
        t_apis = ["uart_config()", "uart_write_bytes()", "uart_read_bytes()", "gpio_config()", "gpio_set_level()",
                  "esp_timer_create()", "AT+OTBR?", "AT+JOIN", "AT+STATE", "AT+SEND"]
        t_errs = ["模组 AT 无响应（TX/RX/波特率/共地错误）", "入网失败（PAN ID/Channel/Master Key 不匹配）",
                  "AT 返回 ERROR（命令集不匹配或参数越界）", "模组未保存 NVM 导致重启后掉网",
                  "外接模组供电跌落（射频发射峰值电流）", "串口事件解析丢行（未按 CRLF 缓冲）",
                  "边界路由器不在同一信道/网络", "2.4 GHz 与 Wi-Fi 同频干扰导致重传"]
        t_note = ("外接 802.15.4/Thread 模组经 UART 与主控连接，主控只实现 AT 状态机与重试；"
                  "Thread 网络必须统一 PAN ID、Channel、Master Key 与边界路由器前缀，入网后保存网络参数并处理父节点切换；"
                  "模组需独立 3.3V 去耦与天线净空，禁止把外接模组能力写成片内射频。")
        thread = B(t_inst, base_pins, t_regs, t_apis, t_errs, t_note, cmds)
    # 以太网：ESP32 家族按外接 W5500 口径（避免把 P4 等未核对 EMAC 写成片内通用能力）
    e_inst = (f"{label}（{model_tag}）通过 SPI 外接 W5500 以太网控制器接入有线网络，由 {sdk0} esp_eth + LwIP 提供 "
              f"netif/TCP/UDP/DHCP；片内射频与以太网可同时工作但需规划 SPI 引脚与供电。")
    e_pins = dedup(base_pins[:8] + [
        "SPI2/SPI3 SCK/MOSI/MISO（W5500，按板级分配，避免 Flash/PSRAM 引脚）",
        "W5500 CS/INT/RST 三根 GPIO（CS 推挽、INT 输入中断、RST 复位）",
        "W5500 3.3V 供电与 100nF 去耦（模块峰值电流约 150 mA 留余量）",
        "RJ45 网络变压器与 W5500 TX/RX 差分对（按模块原理图）",
    ], 16)
    e_regs = dedup(["SPI_CMD_REG", "SPI_USER_REG", "SPI_CLK_REG", "SPI_CONF_REG", "DMA_IN_CONF_REG",
                    "DMA_OUT_CONF_REG", "GPIO_FUNCx_OUT_SEL_CFG_REG", "RTC_CNTL_STATE0_REG",
                    "W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR", "W5500 SIPR/RTR/RCR（源 MAC/重试/退避）",
                    "W5500 Sn_TX_FSR/Sn_RX_RSR（Socket 缓冲）"], 14)
    e_apis = ["spi_bus_initialize()", "spi_bus_add_device()", "esp_netif_init()", "esp_netif_create_default_eth()",
              "esp_eth_mac_new_w5500()", "esp_eth_phy_new_w5500()", "esp_eth_driver_install()",
              "esp_eth_start()", "esp_eth_transmit()", "esp_eth_receive()", "esp_netif_get_ip_info()"]
    e_errs = ["ESP_ERR_INVALID_ARG（SPI 引脚/时钟或 W5500 CS 配置错）", "esp_eth_driver_install 失败（SPI 设备未注册或内存不足）",
              "W5500 读版本寄存器为 0x00/0xFF（MISO/CS/SCK 或供电错误）", "PHY Link Down（网线/变压器/自协商）",
              "DHCP 超时未获 IP（netif 未 start 或网关未开 DHCP）", "TCP 连接超时（ARP 失败/防火墙/端口未监听）",
              "SPI 吞吐不足导致丢包（时钟过高或中断未及时清）", "W5500 中断未清导致反复进 ISR（Sn_IR 未写清）",
              "射频与 SPI 同时工作欠压复位（电源去耦不足）"]
    e_note = ("ESP32 家族本表统一按外接 W5500 SPI 以太网方案，避免把未在对应型号手册核实的片内 EMAC 当作通用能力；"
              "W5500 SPI 时钟先以 10–20 MHz 验证再逐步提高，CS/INT/RST 独立 GPIO 并加 100nF 去耦，RJ45 侧按模块变压器参考设计走 100 Ω 差分；"
              "LwIP netif 由 esp_eth 创建，MAC 地址用 efuse 或模块出厂 MAC，DHCP 与静态 IP 二选一，吞吐测试需同时观察 SPI 错误与丢包。")
    ethernet = B(e_inst, e_pins, e_regs, e_apis, e_errs, e_note, cmds)
    # LoRaWAN：ESP32 家族均外接 SX1262
    l_inst = (f"{model_tag} 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；"
              f"主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成。")
    l_regs = dedup(["SPI_CMD_REG", "SPI_USER_REG", "SPI_CLK_REG", "SPI_CONF_REG", "GPIO_FUNCx_OUT_SEL_CFG_REG",
                    "GPIO_ENABLE_REG", "RTC_CNTL_STATE0_REG", "SX1262 SetStandby/SetRfFrequency/SetModulationParams",
                    "SX1262 SetPacketParams/SetTx/SetRx/SetDioIrqParams", "SX1262 GetIrqStatus/ClearIrqStatus/GetPacketStatus"], 14)
    l_pins = dedup(base_pins[:8] + [
        "SX1262 SCK/MOSI/MISO/CS（SPI，按板级分配）", "SX1262 RESET/BUSY/DIO1（复位输出、忙输入、中断输入）",
        "LoRa 模组 3.3V 供电（发射峰值约 120 mA，100nF+10uF 去耦）", "LoRa 天线 SMA/IPEX 与 50 Ω 匹配（净空 ≥15 mm）",
    ], 16)
    l_apis = ["spi_bus_initialize()", "spi_device_transmit()", "gpio_config()", "gpio_set_level()", "gpio_get_level()",
              "gpio_install_isr_service()", "esp_timer_create()", "esp_sleep_enable_timer_wakeup()",
              "AT+JOIN", "AT+SEND", "RADIO_SET_STANDBY", "RADIO_SET_RF_FREQUENCY", "RADIO_SET_TX"]
    l_errs = ["SPI 读 SX1262 版本/状态为 0x00/0xFF（MISO/CS/复位或供电）", "SX1262 BUSY 一直为高（复位时序/晶振未起振）",
              "DIO1 中断不触发（IRQ 映射未配置或未清 IRQ）", "LoRaWAN OTAA Join 失败（频段/AppKey/网关/天线）",
              "发送占空比超限（未实现信道占空比与退避）", "接收窗口 RX1/RX2 错过（时钟漂移/调度误差）",
              "发射瞬时欠压复位（3.3V 峰值电流不足）", "天线驻波/净空差导致距离短（匹配网络或金属遮挡）",
              "Class A 入网后收不到下行（网关频段/信道不匹配）"]
    l_note = ("LoRaWAN 按地区选择频段（EU868/US915/CN470/AS923 等），OTAA 使用 DevEUI/JoinEUI/AppKey 入网并保存 DevAddr/会话密钥；"
              "Class A 每次上行后开 RX1/RX2 接收，发送间隔受占空比与空中时间约束，SF 越大距离越远但功耗与延迟越高；"
              "SX1262 需稳定的 3.3V 与 100nF+10uF 去耦，RESET/BUSY/DIO1 时序按数据手册，天线 50 Ω 匹配并远离金属与电池。")
    lorawan = B(l_inst, l_pins, l_regs, l_apis, l_errs, l_note, cmds)
    if at_only:
        m_inst = (f"{model_tag} 无内置 Wi-Fi/BLE/802.15.4，MQTT/HTTP/CoAP 经外接 ESP-AT 模组（UART）承载；"
                  f"主控发送 AT+MQTT* 与 AT+CIP* 指令并解析 +MQTTSUBRECV/+IPD 事件，不直接运行 IP 协议栈。")
        m_regs = common_regs_u[:8] + ["ESP-AT 模组 MQTT 会话状态与 UART 事件解析缓冲（无片内 MQTT 寄存器）"]
        m_apis = ["uart_config()", "uart_write_bytes()", "uart_read_bytes()", "gpio_config()", "esp_timer_create()",
                  "AT+MQTTUSERCFG=0,1,\"client\",\"user\",\"pass\",0,0,\"\"", "AT+MQTTCONN=0,\"broker\",1883,0",
                  "AT+MQTTPUB=0,\"topic\",\"payload\",1,0", "AT+MQTTSUB=0,\"topic\",1", "AT+CIPSTART=\"TCP\",\"host\",port"]
        m_errs = ["AT+MQTTCONN 返回 ERROR（broker/端口/客户端 ID/认证参数）", "AT+MQTTPUB ERROR（未连接或 payload 长度超限）",
                  "MQTT CONNACK 0x05（未授权，用户名密码/ACL）", "MQTT CONNACK 0x04（协议版本/Client ID 不合法）",
                  "Keep Alive 超时断线（未发 PING 或网络阻塞）", "订阅消息未回调（未解析 +MQTTSUBRECV 或缓冲溢出）",
                  "QoS1 重复投递（PUBACK 丢失后重发）", "AT 串口命令未以 CRLF 结尾或未等 OK"]
        m_note = ("ESP-AT MQTT 指令以对应 AT 固件版本命令集为准，连接前配置 Client ID/用户名/密码/Keep Alive，发布用 QoS0/1 并处理 PUBACK；"
                  "订阅回调需要预留足够 UART 环形缓冲并在任务中解析 +MQTTSUBRECV；断线后按指数退避重连，遗嘱与 Retain 按业务配置；"
                  "MQTT over TLS 用 8883 与 AT+CIPSTART=\"SSL\" 或模组 MQTT SSL 配置，证书与时间校验按模组 AT 文档。")
        mqtt = B(m_inst, base_pins[:10], m_regs, m_apis, m_errs, m_note, cmds)
        tls_inst = ("外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART=\"SSL\" 或 MQTT SSL 配置），主控不直接解析 X.509；"
                    "主控负责证书版本配置、时间同步、主机名校验参数与握手失败重试。")
        tls_regs = common_regs_u[:7] + ["ESP-AT 模组 SSL 上下文与证书槽位（按模组 AT 命令集）"]
        tls_apis = ["uart_config()", "uart_write_bytes()", "uart_read_bytes()", "esp_timer_create()",
                    "AT+CIPSTART=\"SSL\",\"host\",443", "AT+CIPSSLCONF?", "AT+CIPSSLCONF=0", "AT+CIPSEND", "AT+CIPCLOSE"]
        tls_errs = ["AT+CIPSTART SSL 返回 ERROR（协议/端口/内存不足）", "TLS 握手失败（CA 证书/时间/主机名不匹配）",
                    "证书过期或未配置 SNI（模组返回 SSL 错误）", "模组证书槽位空间不足（未释放旧证书）",
                    "熵源/时间未初始化导致握手随机数异常", "TLS 会话占用导致模组重启（内存不足）",
                    "TLS alert handshake_failure（套件不兼容）", "AT 命令未等待 SSL 连接建立完成"]
        tls_note = ("外接模组 TLS 由模组 AT 固件终止，主控需先同步时间（SNTP/手动）并核对 CA/主机名；"
                    "使用 AT+CIPSTART=\"SSL\" 连接 443/8883，按模组命令集配置证书/SNI 与 TLS 版本；"
                    "握手失败先查证书链、设备时间、SNI 与 broker 端口，再进行数据发送与关闭，避免未握手成功就写入业务数据。")
        tls = B(tls_inst, base_pins[:10], tls_regs, tls_apis, tls_errs, tls_note, cmds)
        n_inst = ("外接 ESP-AT 模组承载 TCP/UDP/HTTP/MQTT 网络连接，主控通过 UART AT 指令建立连接并解析 +IPD 数据；"
                  "无片内 LwIP/PBUF 配置，需在 AT 解析层实现环形缓冲、超时与重连。")
        n_regs = common_regs_u[:8] + ["ESP-AT 模组 +IPD 事件与多连接状态（按 AT 固件命令集）"]
        n_apis = ["uart_config()", "uart_write_bytes()", "uart_read_bytes()", "esp_timer_create()", "gpio_config()",
                  "AT+CIPMUX=1", "AT+CIPSTART=0,\"TCP\",\"host\",port", "AT+CIPSEND=0,len", "AT+CIPCLOSE=0", "AT+CIFSR"]
        n_errs = ["AT+CIPSTART ERROR（连接数已满/协议或端口错）", "AT+CIPSEND ERROR（长度超出单包限制或未连接）",
                  "AT+CIPCLOSE 后本地状态未更新导致重复发送", "+IPD 帧头长度解析错（received length 与 payload 计数不一致）",
                  "多连接 ID 混用导致数据串线（CIPMUX 与连接号未对应）", "AT 应答超时（模组忙或串口任务优先级低）",
                  "心跳超时未重连（NAT 表老化）", "UART DMA 缓冲被覆盖（未使用双缓冲/队列）"]
        n_note = ("外接 AT 模组网络方案需设计命令队列与 +IPD 解析状态机，按连接 ID 分离业务数据；"
                  "TCP 长连接配置 Keepalive 或应用心跳，NAT 超时后按退避重连并重建 MQTT/TLS 会话；"
                  "CIPMUX/CIPSEND 长度与 AT 固件版本相关，UART 环形缓冲容量按峰值吞吐预留，异常先看 AT 错误文本再查无线信号。")
        network = B(n_inst, base_pins[:10], n_regs, n_apis, n_errs, n_note, cmds)
    else:
        m_inst = (f"{label} 运行 {sdk0} esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；"
                  f"MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调。")
        m_regs = dedup(["WIFI_MAC/BB 控制器（无线链路由 netif 提供）", "eFuse 工厂 MAC 区（EFUSE_RD_REG_BASE）",
                        "SPI_CMD_REG", "SPI_USER_REG", "DMA_OUT_CONF_REG", "DMA_IN_CONF_REG",
                        "UART_CONF0_REG", "RTC_CNTL_STATE0_REG", "esp-mqtt 客户端会话状态（无独立硬件寄存器）"], 12)
        m_apis = ["esp_mqtt_client_init()", "esp_mqtt_client_register_event()", "esp_mqtt_client_start()",
                  "esp_mqtt_client_publish()", "esp_mqtt_client_subscribe()", "esp_mqtt_client_unsubscribe()",
                  "esp_mqtt_client_reconnect()", "esp_mqtt_client_stop()", "esp_mqtt_client_destroy()",
                  "esp_http_client_init()", "esp_http_client_perform()", "esp_http_client_cleanup()"]
        m_errs = ["ESP_ERR_MQTT_NO_FREE_CLIENT（客户端句柄耗尽）", "ESP_ERR_MQTT_CONNECT_FAILED（TCP/TLS 建连失败）",
                  "ESP_ERR_MQTT_DISCONNECTED（Keep Alive 超时或 broker 断开）", "ESP_ERR_MQTT_NO_MEM（outbox/发布负载超限）",
                  "MQTT CONNACK 0x05（用户名密码/ACL 拒绝）", "MQTT CONNACK 0x02（Client ID 被拒绝）",
                  "QoS1 重复发布（未处理 PUBACK/重发计数）", "订阅主题通配符层级错误（+ 只匹配单层）",
                  "HTTP 响应 401/403（Token 过期/证书或代理）"]
        m_note = ("esp-mqtt 支持 QoS0/1/2、遗嘱（LWT）、Retain、自动重连与事件回调；客户端 ID 需全局唯一，Keep Alive 60 s 常为折中；"
                  "发布负载大小受 outbox 与网络缓冲限制，大包应分片或改用 HTTP；订阅主题使用层级与通配符（+ 单层、# 多层）并校验权限；"
                  "MQTT over TLS 配 8883 与 CA 证书/主机名校验，重连退避避免惊群，抓包可看 CONNECT/CONNACK/PUBLISH/PUBACK。")
        mqtt = B(m_inst, base_pins[:10], m_regs, m_apis, m_errs, m_note, cmds)
        t_inst = (f"{label} 使用 {sdk0} esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 配置），"
                  f"硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 配置启用；证书与时间源由应用提供。")
        t_regs = dedup(["mbedTLS SSL 上下文（esp_tls / esp_mqtt 配置）", "eFuse 密钥/校准区（EFUSE_RD_REG_BASE）",
                        "硬件 AES/SHA/RSA/HMAC/RNG 加速块（按型号 TRM 与 SDK 配置）", "UART_CONF0_REG",
                        "SPI_CMD_REG", "DMA_OUT_CONF_REG", "RTC_CNTL_STATE0_REG", "GPIO_ENABLE_REG"], 12)
        t_apis = ["esp_tls_init()", "esp_tls_conn_new_sync()", "esp_tls_conn_http_new_sync()",
                  "esp_tls_conn_write()", "esp_tls_conn_read()", "esp_tls_conn_destroy()",
                  "esp_crt_bundle_attach()", "mbedtls_ssl_conf_authmode()", "mbedtls_x509_crt_parse()",
                  "esp_random()", "esp_sha()", "esp_aes_crypt_cbc()"]
        t_errs = ["ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED（证书/套件/网络）", "ESP_ERR_MBEDTLS_X509_CRT_PARSE_FAILED（CA PEM/DER 格式错）",
                  "ESP_ERR_MBEDTLS_SSL_CONF_FAILED（配置结构未初始化）", "证书过期或系统时间未同步（NotBefore/NotAfter 校验失败）",
                  "主机名不匹配（SNI 或 CN/SAN 不一致）", "TLS 内存不足（同时会话/大证书/大缓冲）",
                  "硬件加密加速未启用导致握手慢（按型号 DS 核对）", "熵源初始化失败（RNG 未就绪/上电时间短）",
                  "TLS 1.0/1.1 被 broker 拒绝（仅允许 1.2/1.3）"]
        t_note = ("ESP-IDF esp-tls 默认基于 mbedTLS，启用 CA 校验与主机名校验，生产环境禁止关闭证书验证；"
                  "证书用 PEM/DER 解析，系统时间可通过 SNTP 或 RTC 同步，过期由应用处理；双向 mTLS 需配置客户端证书与私钥并保护密钥存储；"
                  "TLS 占用较多 RAM/栈，按会话数调整 mbedTLS 配置并复用连接，硬件加密加速以型号 TRM 与 SDK 菜单为准。")
        tls = B(t_inst, base_pins[:10], t_regs, t_apis, t_errs, t_note, cmds)
        ifaces = []
        if wifi_int:
            ifaces.append("内置 Wi-Fi")
        if thread_int:
            ifaces.append("内置 802.15.4（Thread）")
        ifaces.append("外接 W5500 以太网")
        n_inst = (f"{label} 使用 {sdk0} LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，"
                  f"网络接口可为{'、'.join(ifaces)}；可配合 esp_netif_get_ip_info 与抓包/日志排查。")
        n_regs = dedup(["LwIP netif/pbuf/memp 配置（menuconfig）", "esp_netif DHCP/DNS/IPv6 配置",
                        "WIFI_MAC/BB 控制器或 W5500 Socket 状态", "eFuse MAC 区（EFUSE_RD_REG_BASE）",
                        "UART_CONF0_REG", "SPI_CMD_REG", "DMA_OUT_CONF_REG", "DMA_IN_CONF_REG",
                        "RTC_CNTL_STATE0_REG", "GPIO_ENABLE_REG"], 12)
        n_apis = ["socket()", "bind()", "listen()", "accept()", "connect()", "send()", "recv()",
                  "setsockopt()", "select()", "poll()", "getaddrinfo()", "esp_netif_get_ip_info()",
                  "esp_netif_get_dns_info()", "esp_netif_set_hostname()"]
        n_errs = ["socket 返回 -1/errno EMFILE（LwIP 文件描述符耗尽）", "connect 返回 ETIMEDOUT（路由/ARP/防火墙或信号弱）",
                  "connect 返回 ECONNREFUSED（对端端口未监听）", "send 返回 ENOBUFS/EWOULDBLOCK（发送缓冲/pbuf 不足）",
                  "recv 返回 0（对端正常关闭）或 ECONNRESET（RST 复位）", "DHCP 超时未获地址（netif 未启动/热点无 DHCP）",
                  "DNS 解析失败（EAI_AGAIN/未配置 DNS 或代理）", "TCP 半开连接（未启用 Keepalive/应用心跳）",
                  "select 超时（fd_set 未每轮重建或超时单位错误）"]
        n_note = ("LwIP socket API 返回值与 errno 需逐项处理，非阻塞 socket 配合 select/poll 或任务通知；"
                  "TCP Keepalive 用于探测半开连接，应用层仍需心跳/超时重连；发送大块数据关注 pbuf/memp 与 TCP_SND_BUF 配置，避免长时间阻塞；"
                  "网络排查先看 DHCP/IP/网关/DNS 与 ARP，再抓包看握手/重传；Wi-Fi/Thread/W5500 接口切换时使用不同 netif 与路由优先级。")
        network = B(n_inst, base_pins[:10], n_regs, n_apis, n_errs, n_note, cmds)
    return {"wifi": wifi, "ble": ble, "ethernet": ethernet, "thread": thread, "lorawan": lorawan,
            "mqtt": mqtt, "tls": tls, "network": network}


# ===================================================================== 2. STM32 各系列
_STM32_ETH_KEYS = {"stm32-f2", "stm32-f4", "stm32-f7", "stm32-h5", "stm32-h7", "stm32-mp1"}
_STM32_HDR_PREF = {
    "stm32-f0": "f0", "stm32-f1": "f1", "stm32-f2": "f2", "stm32-f3": "f3", "stm32-f4": "f4",
    "stm32-f7": "f7", "stm32-g0": "g0", "stm32-g4": "g4", "stm32-h5": "h5", "stm32-h7": "h7",
    "stm32-l0": "l0", "stm32-l1": "l1", "stm32-l4": "l4", "stm32-l5": "l5",
    "stm32-u0-u5": "u5", "stm32-wb-wl": "wb", "stm32-mp1": "mp1", "stm32-cross": "f4",
}


def stm32_header(key, meta=None):
    m = meta or SUB[key]
    v = str(m.get("variant", "")).upper()
    lab = str(m.get("label", "")).upper()
    if key == "stm32-u0-u5":
        if "U0" in v:
            return "stm32u0xx_hal.h"
        if "U5" in v:
            return "stm32u5xx_hal.h"
        return "stm32u5xx_hal.h" if "U5" in lab and "U0" not in lab else "stm32u0xx_hal.h"
    if key == "stm32-wb-wl":
        if "WL" in v:
            return "stm32wlxx_hal.h"
        if "WB" in v:
            return "stm32wbxx_hal.h"
        return "stm32wlxx_hal.h" if ("WL" in lab and "WB" not in lab) else "stm32wbxx_hal.h"
    return f"stm32{_STM32_HDR_PREF.get(key, 'f4')}xx_hal.h"


def _stm32_build(key, variant, meta, d):
    label = meta["label"]
    sdk = meta["sdk"]
    sdk0 = sdk.split(" / ")[0]
    docv = meta["docver"].split(" / ")[0]
    is_mp1 = key == "stm32-mp1"
    is_wb = key == "stm32-wb-wl" and bool(variant and "WB" in variant.upper() and "WL" not in variant.upper())
    is_wl = key == "stm32-wb-wl" and bool(variant and "WL" in variant.upper())
    eth_int = bool(d["ethernet"])
    wifi_int = bool(d["wifi"])
    ble_int = bool(d["ble"])
    thread_int = bool(d["thread"])
    lora_int = bool(d["lorawan"])
    ip_native = eth_int  # 有内置 ETH/MP1 Linux 的系列用 LwIP + mbedTLS；其余用外接 AT 网关
    mp1_txt = "MP1 的 A7 Linux 侧可用 wpa_supplicant/NetworkManager 管理 SDIO/USB 无线网卡" if key == "stm32-mp1" else "按具体型号支持 USB-OTG/FS 或主机侧网络管理"
    model_txt = label
    if key == "stm32-wb-wl":
        if is_wl:
            model_txt = f"STM32WL（{variant}）"
            supp = "STM32WL 内置 Sub-GHz 射频（LoRa/(G)FSK，按具体型号），无 Wi-Fi/BLE/802.15.4 与内置以太网 MAC；Wi-Fi/BLE/Thread/MQTT/TLS 均按外接模组或主机侧口径。"
        elif is_wb:
            model_txt = f"STM32WB（{variant}）"
            supp = "STM32WB 内置 2.4 GHz BLE 5.x 与 IEEE 802.15.4（Thread/Zigbee 由协议栈支持），无 Wi-Fi/LoRa/内置以太网 MAC；Wi-Fi/LoRa/以太网按外接模组口径。"
        else:
            supp = "STM32WB/WL 是双无线子系列：WB 提供 BLE/802.15.4，WL 提供 Sub-GHz LoRa/(G)FSK；按具体型号选择，不能把 WB 的 BLE 或 WL 的 LoRa 互相套用。"
    elif eth_int:
        supp = f"{label}（{sdk0}）按内置 ETH MAC + RMII/MII 与 LwIP 口径；Wi-Fi/BLE/Thread/LoRaWAN 通过 UART/SPI 外接模组，TLS 使用 mbedTLS（按内存配置裁剪）。"
    else:
        supp = f"{label}（{sdk0}）无内置 ETH MAC 的通用型号按外接 W5500/ESP-AT 模组口径；Wi-Fi/BLE/Thread/LoRaWAN 经 UART/SPI 外接，MQTT/TLS/网络可由外接网关或 W5500+LwIP 承载，禁止调用不存在的片内无线外设。"
    if key == "stm32-mp1":
        supp = "STM32MP1 由 Cortex-A7（OpenSTLinux）+ Cortex-M4 组成：A7 侧用 Linux 网络栈/BlueZ/wpa_supplicant，M4 侧用 HAL/RTOS 经 RPMsg 协同；Wi-Fi/BLE 可按板卡或 USB/SDIO 扩展，以太网走 Linux eth0/GMAC。"
    if key == "stm32-f1":
        supp += " 本表按 F103 等通用型号无内置 ETH 的口径；F105/F107 互联型若使用内置 ETH，请另按 RM0008 与板级原理图核对。"
    base_pins = dedup([
        "USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线）",
        "USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）",
        "SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）",
        "I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）",
        "USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持）",
        "SWDIO/SWCLK（PA13/PA14，调试与烧录保留）",
        "HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装）",
        "NRST/BOOT0（复位与启动模式，外设不得强拉）",
        "3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地）",
        "外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位）",
        "ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属）",
    ])
    if key == "stm32-mp1":
        base_pins = dedup(meta.get("pins", [])[:11] + base_pins + [
            "板级 40-pin 扩展排针（DK1/DK2 原理图，3.3V 逻辑）",
            "Linux 侧 eth0/RJ45 与 PHY 复位/中断 GPIO（按板级 DT）",
        ], 18)
    elif eth_int:
        base_pins = dedup(base_pins + [
            "ETH RMII 引脚组（REF_CLK/MDIO/MDC/CRS_DV/RXD0/RXD1/TX_EN/TXD0/TXD1，按 AF 表与 PHY 原理图）",
            "ETH PHY 复位/中断 GPIO（按板级原理图，50 MHz 参考时钟按 PHY 要求）",
        ], 16)
    # 关键系列差异：加入 R02 已核验的本系列引脚事实（仅同型号，不串系列）
    own = [p for p in meta.get("pins", []) if not re.search(r"TIM|ADC|PWM|舵机|电机|光敏", p)]
    base_pins = dedup(base_pins + own[:4], 16)
    uart_sr = "USART_SR" if key == "stm32-f1" else "USART_ISR"
    hdr = stm32_header(key, {"label": label})
    cmds_extra = ["cmake --build build --target firmware", "STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst",
                  "openocd -f interface/stlink.cfg -f target/stm32f4x.cfg",
                  "picocom -b 115200 /dev/ttyUSB0"]
    if is_mp1:
        cmds_extra = ["ip -br addr", "wpa_cli -i wlan0 status", "bluetoothctl show", "ethtool eth0",
                      "tcpdump -i eth0 -nn -c 20", "dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb > board.dts"]
    cmds = meta_cmds(meta, cmds_extra, 14)
    if key == "stm32-mp1":
        cmds = dedup(cmds_extra + list(meta.get("commands", [])), 14)
    # Wi-Fi
    if wifi_int:
        # 目前 STM32 单平台表中未把任何片内 Wi-Fi 写成通用能力；保留分支便于未来扩展
        wifi = B(f"{model_txt} 内置 Wi-Fi", base_pins, ["WIFI 控制器（按型号）"], ["esp_wifi_start()"], ["ESP_ERR_WIFI_INIT"], "按对应型号手册。", cmds)
    else:
        wifi = B(
            f"{model_txt} 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 {sdk0} HAL UART 驱动与 AT 状态机；"
            f"USB 口可接 USB-Wi-Fi 网卡（{mp1_txt}），本表不把 Wi-Fi 写成片内射频。",
            base_pins,
            ["USART_CR1", "USART_CR2", "USART_CR3", "USART_BRR", uart_sr, "USART_RDR/USART_TDR",
             "GPIO 配置寄存器（按系列 RM 的 GPIO 章节）", "EXTI_IMR/EXTI_RTSR（模组 INT/RDY 输入）",
             "DMA_ISR/DMA_CCR（USART RX DMA，按系列）", "RCC_APB2ENR/RCC_APB1ENR（USART/SPI 时钟使能）"],
            ["HAL_UART_Init()", "HAL_UART_Transmit()", "HAL_UART_Receive_IT()", "HAL_UART_Receive_DMA()",
             "HAL_UART_AbortReceive_IT()", "HAL_GPIO_EXTI_Callback()", "HAL_DMA_Start_IT()", "HAL_GetTick()",
             "AT+CWMODE=1", "AT+CWJAP=\"ssid\",\"password\"", "AT+CIFSR", "AT+CIPSTART=\"TCP\",\"host\",port"],
            ["AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）", "HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起）",
             "HAL_UART_Transmit 超时（波特率/时钟源/电平不匹配）", "USART 溢出 ORE/FE/NE/PE 置位（未清标志或地线干扰）",
             "AT ERROR（模组未就绪/命令集或 CRLF 不匹配）", "模组射频发射时 3.3V 跌落导致 HardFault/复位",
             "EXTI 中断未进（EXTI 配置/优先级或 SYSCFG 时钟未开）", "5V TTL 直连 3.3V USART 损坏引脚（需电平转换）"],
            "STM32 接 ESP-AT 模组时 USART TX/RX 交叉并共地，USART 时钟与波特率按 PCLK 重算（115200 8N1 先验证），RX 用 DMA/IDLE 或逐字节中断配环形缓冲；"
            "AT 模组 EN 引脚 RC 复位并留 500 ms 启动时间，INT/READY 接 EXTI 避免主循环盲等；"
            f"USB 接口仅按具体系列型号支持（需外部晶振与 VBUS 检测）；{mp1_txt}。",
            cmds,
        )
    # BLE
    if ble_int:
        ble = B(
            f"{model_txt} 使用片上 2.4 GHz BLE 射频（{sdk0} 与 ST 无线协议栈/CubeWB 工程；协议栈由射频核/应用核协同），"
            f"应用核负责 GAP/GATT 事件、连接参数与低功耗状态切换，射频校准与天线匹配按 ST 参考设计。",
            dedup(base_pins + ["2.4 GHz 射频引脚/ANT（WB 射频前端，50 Ω 匹配，按 ST 参考设计）",
                               "HSE32 外部 32 MHz 晶振（射频与协议栈必需，负载电容按 DS）",
                               "SMPS 电感/电源引脚（WB 按参考设计，去耦 100nF+10uF）"], 16),
            ["RCC_CSR/RCC_BDCR（HSE32/LSE 与射频时钟）", "PWR_CR1/PWR_CR2（低功耗模式与射频域保持）",
             "RTC_CR/RTC_ISR（低功耗唤醒时基）", "HSEM_RL（双核硬件信号量，按系列 RM）",
             "IPCC_CR/IPCC_SR（应用核/射频核通信通道）", "USART_CR1/USART_BRR（调试串口）",
             "GPIO 复用/模式配置寄存器（RF 与时钟引脚，按系列 RM）", "EXTI_IMR（唤醒/中断输入）"],
            ["HAL_RCC_OscConfig()", "HAL_PWR_EnterSTOPMode()", "HAL_UART_Transmit()", "HAL_GetTick()",
             "HAL_GPIO_Init()", "HAL_GPIO_EXTI_Callback()", "CubeWB BLE 协议栈初始化（按工程）",
             "CubeWB GAP 广播启动（按工程）", "CubeWB GATT 服务/通知接口（按工程）", "NVIC 优先级配置（保留射频栈中断优先级）"],
            ["BLE 不可用（射频核未启动或协议栈未初始化）", "HSEM 未释放/IPCC 通道忙导致双核死锁（HardFault/停摆）",
             "Stop 模式被协议栈阻止或无法唤醒（未按无线低功耗流程进入）", "HSE32 未就绪导致射频频偏/协议栈初始化失败",
             "天线匹配差或净空不足导致连接距离短/RSSI 低", "GATT 服务注册失败（属性表/内存不足或顺序错误）",
             "连接参数被对端拒绝（interval/latency/timeout 超规范）", "调试器未断开导致低功耗电流偏高"],
            "STM32WB 的 BLE/802.15.4 协议栈运行在射频核，应用核经 IPCC/HSEM 与共享表交互；HSE32 32 MHz 是射频必需时钟，负载电容与天线 50 Ω 匹配按 ST 参考设计；"
            "进入 Stop 前通过协议栈允许低功耗并确认射频状态，唤醒后重建时钟/串口；调试 BLE 用空口抓包与协议栈日志，不要用普通 GPIO 翻转替代协议时序。",
            cmds,
        )
    else:
        ble = B(
            f"{model_txt} 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），"
            f"HAL UART 使用 DMA/中断接收并保存连接状态。" + ("STM32WB 子系列可用片内 BLE/802.15.4，STM32WL 子系列仅支持 Sub-GHz，按具体型号核对。" if key == "stm32-wb-wl" else ""),
            base_pins,
            ["USART_CR1", "USART_CR2", "USART_CR3", "USART_BRR", uart_sr, "USART_RDR/USART_TDR",
             "DMA_ISR/DMA_CCR（USART RX 环形缓冲）", "GPIO 输出/模式配置寄存器（EN/STATE，按系列 RM）",
             "EXTI_IMR（模组 STATE 中断）", "RCC_APB1ENR/RCC_APB2ENR（USART 时钟使能）"],
            ["HAL_UART_Init()", "HAL_UART_Transmit()", "HAL_UART_Receive_IT()", "HAL_UART_Receive_DMA()",
             "HAL_UART_AbortReceive_IT()", "HAL_GPIO_WritePin()", "HAL_GPIO_EXTI_Callback()", "HAL_GetTick()",
             "AT+BLEINIT", "AT+BLEADVSTART", "AT+BLEGATTSNTFY"],
            ["BLE 模组 AT 无响应（TX/RX 反接、波特率或共地）", "HAL_UART_Receive_DMA 不触发 IDLE（DMA 未清标志/未重挂）",
             "AT 返回 ERROR（模组固件命令集不匹配）", "广播停止后未重开（连接结束状态未处理）",
             "模组 STATE 中断抖动（未去抖/EXTI 边沿配置错）", "串口环形缓冲溢出（任务优先级或解析阻塞）",
             "模组供电跌落导致重启（射频峰值电流/去耦不足）", "5V 模组直连 3.3V USART（电平不匹配）"],
            "外接 BLE 模组经 USART 与 STM32 连接，TX/RX 交叉、共地并确认 3.3V 电平；USART 用 DMA+IDLE 或接收中断配合环形缓冲，AT 响应按 CRLF 行解析并设置超时；"
            "模组 EN/STATE 用 GPIO/EXTI 管理，断线后按状态机重新广播；模组天线净空与 50 Ω 匹配按模组规格书，主控不直接操作 BLE 射频寄存器。",
            cmds,
        )
    # Ethernet
    if eth_int:
        eth = B(
            f"{model_txt} 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），"
            f"由 {sdk0} ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置。",
            base_pins,
            ["ETH_MACCR", "ETH_MACFFR", "ETH_MACMDIOAR", "ETH_MACMDIODR", "ETH_DMABMR",
             "ETH_DMATDLAR", "ETH_DMARDLAR", "ETH_DMASR", "ETH_MACDBGR",
             "RCC_AHB1ENR（以太网/GPIO/DMA 时钟，按系列 RM）", "SYSCFG_PMC（RMII 选择，按系列）"],
            ["HAL_ETH_Init()", "HAL_ETH_Start()", "HAL_ETH_Start_IT()", "HAL_ETH_TransmitFrame()",
             "HAL_ETH_GetReceivedFrame()", "HAL_ETH_GetReceivedFrame_IT()", "HAL_ETH_ReadPHYRegister()",
             "HAL_ETH_WritePHYRegister()", "MX_LWIP_Init()", "tcpip_init()", "netif_add()", "ethernetif_init()"],
            ["HAL_ETH_Init 返回 HAL_ERROR（RMII 50 MHz 时钟/PHY 复位/引脚 AF 错）", "PHY Link Down（网线/变压器/自协商/PHY 地址错）",
             "ETH_DMASR 置 RBU/TBU（DMA 描述符所有权/缓冲地址错）", "LwIP netif 未 UP（DHCP 超时/网关未开 DHCP）",
             "HAL_ETH_TransmitFrame 超时（描述符耗尽/PHY 未 Link）", "HardFault（PHY 寄存器空指针/描述符非对齐/栈溢出）",
             "TCP 连接超时（ARP 失败/防火墙/端口未监听）", "LwIP ERR_MEM（pbuf/memp 堆不足）",
             "MAC 地址冲突或全 0（eFuse/OTP 未烧写或未设置）"],
            "RMII 模式下 REF_CLK 为 50 MHz（由 PHY 或 MCU 输出，按板卡选择），TX/RX 差分对 100 Ω 走线并靠近 PHY，MDIO/MDC 上拉按 PHY 手册；"
            "ETH DMA 描述符与缓冲需对齐并注意 Cache 维护（带 D-Cache 的 H7/H5 等系列），PHY 地址与复位时序按原理图确认；"
            "LwIP 的 DHCP/静态 IP、MAC 地址与 netif 状态需初始化顺序正确，调试先看 PHY 链路与 ARP 再看 TCP/TLS；吞吐测试关注描述符数量与 pbuf 配置。",
            cmds,
        )
    else:
        eth = B(
            f"{model_txt} 经 SPI1 外接 W5500 以太网控制器，主控用 {sdk0} HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，"
            f"可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO。",
            base_pins,
            ["SPI_CR1", "SPI_CR2", "SPI_SR", "SPI_DR", "GPIO 输出/模式配置寄存器（CS/RST/INT，按系列 RM）",
             "EXTI_IMR/EXTI_RTSR（W5500 INT 输入）", "DMA_ISR（SPI DMA 可选）",
             "RCC_APB2ENR/RCC_APB1ENR（SPI/GPIO 时钟）", "W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR",
             "W5500 SIPR/RTR/RCR", "W5500 Sn_TX_FSR/Sn_RX_RSR"],
            ["HAL_SPI_Init()", "HAL_SPI_Transmit()", "HAL_SPI_TransmitReceive()", "HAL_SPI_Transmit_DMA()",
             "HAL_GPIO_WritePin()", "HAL_GPIO_EXTI_Callback()", "HAL_Delay()", "HAL_GetTick()",
             "HAL_SPI_Abort_IT()", "W5500 Sn_CR 写寄存器（Socket 打开/连接/发送/接收）"],
            ["W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错）", "HAL_SPI_Transmit 返回 HAL_TIMEOUT/HAL_BUSY（SPI 时钟或状态标志未清）",
             "PHY Link Down（网线/变压器/W5500 复位未完成）", "Socket 打开失败（Sn_CR 未清或端口被占用）",
             "Sn_IR 中断未清导致反复进 EXTI 回调", "TCP 连接超时（ARP 失败/对端未监听/路由错）",
             "SPI 读写数据错位（CPOL/CPHA 模式或 CS 时序）", "W5500 供电不足/复位异常（3.3V 与去耦）",
             "DMA 与 SPI 同时使用导致数据损坏（缓存一致性问题）"],
            "W5500 使用 SPI 模式 0、先以 10–20 MHz 验证通信再提高，CS 在事务全程拉低并满足建立/保持时间，INT 接 EXTI 下降沿且清 Sn_IR；"
            "W5500 复位后等待 PHY Link 就绪再开 Socket，网络参数（MAC/IP/子网/网关）与 Socket 端口/模式按寄存器写入；"
            "SPI 走线短并共地，3.3V 电源加 100nF+10uF 去耦；若用 LwIP 接入需实现 W5500 驱动与 netif 并在收包中断中及时排空 RX 缓冲。",
            cmds,
        )
    # Thread / 802.15.4
    if thread_int:
        thread = B(
            f"{model_txt} 使用片上 IEEE 802.15.4 射频（由 ST CubeWB 的 Thread/802.15.4 协议栈运行于射频核，应用核处理 CoAP/UDP/IPv6），"
            f"Thread 节点角色、入网参数与低功耗由协议栈管理，Wi-Fi 不属本型号片内能力。",
            dedup(base_pins + ["2.4 GHz 射频前端/ANT（50 Ω 匹配，按 ST 参考设计）", "HSE32 晶振（射频必需）"], 16),
            ["IPCC_CR/IPCC_SR（应用核与射频核共享通道）", "HSEM_RL（双核信号量）", "PWR_CR1/PWR_CR2（Stop/射频保持）",
             "RCC_CSR/RCC_BDCR（HSE32/LSE 时钟）", "RTC_CR/RTC_ISR（低功耗时基）", "USART_CR1（调试串口）",
             "EXTI_IMR（唤醒源）", "GPIO 复用/模式配置寄存器（射频与晶振引脚，按系列 RM）"],
            ["HAL_RCC_OscConfig()", "HAL_PWR_EnterSTOPMode()", "HAL_UART_Transmit()", "HAL_GetTick()",
             "HAL_GPIO_Init()", "HAL_NVIC_SetPriority()", "CubeWB 802.15.4 协议栈初始化（按工程）",
             "CubeWB Thread 入网/角色启动接口（按工程）", "CoAP/UDP 回调处理（应用核）"],
            ["802.15.4 协议栈未启动/射频核未就绪", "HSEM 未释放或 IPCC 通道阻塞导致双核死锁", "Thread 入网失败（Master Key/PAN ID/Channel 或边界路由器不在网）",
             "低功耗模式被协议栈阻止或唤醒源未配置", "HSE32 频偏/天线匹配差导致丢包", "IPv6 前缀未下发（边界路由器 NAT64/SLAAC 配置）",
             "节点重启后 NVM 参数丢失（未保存网络配置）", "调试器连接导致 Stop 功耗偏高"],
            "STM32WB 的 802.15.4/Thread 协议栈位于射频核，应用核经 IPCC/HSEM 协同；Thread 入网需统一 Channel、PAN ID、Master Key 与边界路由器，"
            "边界路由器通过 Wi-Fi/以太网回程下发 IPv6 前缀；低功耗 SED 需父节点轮询与协议栈允许 Stop，HSE32 与 50 Ω 天线按 ST 参考设计保证频偏；"
            "与 BLE 共用 2.4 GHz 射频时由协议栈安排共存，避免应用层同时强制两种射频全速。",
            cmds,
        )
    else:
        thread = B(
            f"{model_txt} 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），"
            f"主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设。",
            base_pins,
            ["USART_CR1", "USART_CR2", "USART_CR3", "USART_BRR", uart_sr, "USART_RDR/USART_TDR",
             "SPI_CR1/SPI_SR/SPI_DR（SPI 模组可选）", "GPIO 输出/模式配置寄存器（EN/RST/INT，按系列 RM）",
             "EXTI_IMR/EXTI_RTSR（模组事件中断）", "DMA_ISR（UART RX DMA）"],
            ["HAL_UART_Init()", "HAL_UART_Transmit()", "HAL_UART_Receive_IT()", "HAL_UART_Receive_DMA()",
             "HAL_GPIO_WritePin()", "HAL_GPIO_EXTI_Callback()", "HAL_GetTick()",
             "AT+JOIN", "AT+STATE", "AT+SEND"],
            ["模组 AT 无响应（电平/波特率/共地）", "入网失败（PAN ID/Channel/Master Key 或边界路由器不匹配）",
             "AT 返回 ERROR（命令集/参数格式错）", "HAL_UART_Receive_IT 未重挂导致丢事件",
             "模组 NVM 未保存导致重启掉网", "模组供电跌落（射频峰值电流）",
             "边界路由器前缀/防火墙阻断 IPv6", "串口解析缓冲溢出（事件行过长）"],
            "外接 802.15.4/Thread 模组通过 USART 与 STM32 通信时，TX/RX 交叉并共地，AT 事件按 CRLF 缓冲与超时处理；"
            "Thread 入网参数（Channel/PAN ID/Master Key）需与边界路由器一致，入网成功后保存参数并处理父节点切换；"
            +("若使用 MP1 的 A7 Linux 侧，可用 USB 802.15.4 协调器 + otbr-agent 作为边界路由器，主控仅需通过网口/串口访问业务数据。" if is_mp1 else "主控仅需通过网口/串口访问业务数据，不依赖主机侧协调器。"),
            cmds,
        )
    # LoRaWAN
    if lora_int:
        lorawan = B(
            f"{model_txt} 内置 Sub-GHz 射频（LoRa/(G)FSK，发射功率与频段按具体型号 DS），由 ST CubeWL 的 SUBGHZ 驱动与 LoRaWAN 协议栈管理；"
            f"应用核处理入网、上下行与低功耗，Sub-GHz 天线网络按 ST 参考设计匹配。",
            dedup(base_pins + ["SUBGHZ 射频引脚/ANT（Sub-GHz 50 Ω 匹配，按频段设计）", "HSE32 晶振（射频必需）",
                               "射频前端电源/去耦（PA 供电按参考设计，100nF+10uF）"], 16),
            ["SUBGHZ 射频控制器（CubeWL SUBGHZ 驱动）", "RCC_APB3ENR/RCC_CSR（SUBGHZ 与 HSE32 时钟，按系列 RM）",
             "PWR_CR1/PWR_CR2（低功耗模式与射频保持）", "RTC_CR/RTC_ISR（接收窗口与定时唤醒）",
             "USART_CR1/USART_BRR（调试串口）", "GPIO 复用/模式配置寄存器（射频/晶振引脚，按系列 RM）",
             "EXTI_IMR（唤醒/中断输入）", "DMA_ISR（调试串口 DMA 可选）"],
            ["HAL_RCC_OscConfig()", "HAL_PWR_EnterSTOPMode()", "HAL_UART_Transmit()", "HAL_RTCEx_SetWakeUpTimer_IT()",
             "CubeWL SUBGHZ 射频初始化（按工程）", "CubeWL LoRaWAN OTAA Join 接口（按工程）",
             "CubeWL LoRaWAN 上行发送/接收窗口接口（按工程）", "HAL_GPIO_Init()", "HAL_NVIC_SetPriority()"],
            ["SUBGHZ 射频初始化失败（HSE32/供电/频段配置）", "OTAA Join 失败（频段/AppKey/网关/天线）",
             "发送占空比超限（未实现地区占空比与退避）", "接收窗口 RX1/RX2 错过（RTC 时钟漂移/调度）",
             "Sub-GHz 天线驻波差/净空不足（匹配网络或金属遮挡）", "发射瞬时欠压复位（PA 供电/去耦不足）",
             "低功耗模式无法进入或功耗偏高（射频/调试器/时钟）", "NVM 未保存会话导致重启后重新入网"],
            "STM32WL 内置 Sub-GHz 射频，需按地区频段（EU868/US915/CN470/AS923 等）设计 50 Ω 匹配与谐波滤波，HSE32 为射频与协议栈提供时钟；"
            "LoRaWAN OTAA 使用 DevEUI/JoinEUI/AppKey 入网并保存会话，Class A 上行后开 RX1/RX2，发送间隔受占空比与空中时间限制；"
            "PA 供电与去耦按 ST 参考设计，低功耗测试断开调试器并关闭未用外设，天线远离金属与电池以保证链路预算。",
            cmds,
        )
    else:
        lorawan = B(
            f"{model_txt} 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；"
            f"射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力。",
            base_pins,
            ["SPI_CR1", "SPI_CR2", "SPI_SR", "SPI_DR", "GPIO 输出/模式配置寄存器（CS/RESET/BUSY/DIO1，按系列 RM）",
             "EXTI_IMR/EXTI_RTSR（DIO1 中断）", "USART_CR1/USART_BRR（AT 模组串口）",
             "RCC_APB2ENR/RCC_APB1ENR（SPI/USART 时钟）", "SX1262 SetStandby/SetRfFrequency/SetTx/SetRx 命令",
             "SX1262 SetDioIrqParams/GetIrqStatus/ClearIrqStatus", "SX1262 SetPaConfig/SetPacketParams"],
            ["HAL_SPI_Init()", "HAL_SPI_TransmitReceive()", "HAL_GPIO_WritePin()", "HAL_GPIO_ReadPin()",
             "HAL_GPIO_EXTI_Callback()", "HAL_UART_Transmit()", "HAL_UART_Receive_IT()", "HAL_GetTick()",
             "AT+JOIN", "AT+SEND", "SX1262 RADIO_SET_STANDBY/RADIO_SET_RF_FREQUENCY"],
            ["SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电）", "SX1262 BUSY 常高（复位时序/晶振/供电）",
             "DIO1 中断未触发（IRQ 映射/EXTI 配置/未清 IRQ）", "LoRaWAN Join 失败（频段/AppKey/网关/天线）",
             "HAL_SPI_TransmitReceive 超时（SPI 时钟/片选/模式）", "发送间隔超占空比或 RX 窗口错过（定时器误差）",
             "3.3V 发射瞬时跌落导致复位（去耦/供流不足）", "天线匹配差导致距离短/驻波高",
             "AT 模组响应解析错（CRLF/超时/事件缓冲）"],
            "外接 LoRa 模组时 SPI 模式 0、时钟先低后高验证，RESET 拉低保持后释放并等待 BUSY 变低，DIO1 接 EXTI 下降沿触发收发完成；"
            "LoRaWAN 需按地区频段与占空比调度，OTAA 入网后保存 DevAddr/会话密钥，Class A 上行后开 RX1/RX2；"
            "SX1262 3.3V 供电加 100nF+10uF 并留发射峰值余量，天线 50 Ω 匹配与净空按模组规格书，AT 模组则按 CRLF 行状态机处理。",
            cmds,
        )
    # 通用 AT/IP 分支辅助
    if not ip_native:
        mqtt = B(
            f"{model_txt} 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），"
            f"主控用 {sdk0} HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本表以 AT 状态机为主线。",
            base_pins,
            ["USART_CR1", "USART_CR2", "USART_CR3", "USART_BRR", uart_sr, "USART_RDR/USART_TDR",
             "DMA_ISR/DMA_CCR（USART RX DMA）", "GPIO 输出/模式配置寄存器（模组 EN/STATE，按系列 RM）",
             "EXTI_IMR（模组事件中断）", "RCC_APB2ENR/RCC_APB1ENR（USART 时钟）"],
            ["HAL_UART_Init()", "HAL_UART_Transmit()", "HAL_UART_Receive_IT()", "HAL_UART_Receive_DMA()",
             "HAL_UART_AbortReceive_IT()", "HAL_GPIO_WritePin()", "HAL_GPIO_EXTI_Callback()", "HAL_GetTick()",
             "AT+MQTTUSERCFG=0,1,\"client\",\"user\",\"pass\",0,0,\"\"", "AT+MQTTCONN=0,\"broker\",1883,0",
             "AT+MQTTPUB=0,\"topic\",\"payload\",1,0", "AT+MQTTSUB=0,\"topic\",1"],
            ["AT+MQTTCONN 返回 ERROR（broker/端口/认证/网络未就绪）", "MQTT CONNACK 0x05（用户名密码/ACL 拒绝）",
             "MQTT CONNACK 0x02（Client ID 被拒绝）", "Keep Alive 超时断线（未发 PING 或任务阻塞）",
             "AT+MQTTPUB ERROR（未连接/负载超长）", "USART ORE/FE 置位导致 AT 响应乱码",
             "HAL_UART_Receive_IT 未重挂导致事件丢失", "DMA 环形缓冲覆盖未及时取出数据"],
            "AT 网关方式下 MQTT 连接、发布、订阅由模组完成，STM32 需实现 USART DMA 环形缓冲 + IDLE 中断与 CRLF 行解析；"
            "Client ID 全局唯一，QoS0/1 按业务选择并处理 PUBACK/重试；Keep Alive 与断线退避避免 broker 踢线，MQTT over TLS 走 8883 并配置模组 SSL 证书/时间；"
            "若使用 W5500+LwIP+MQTT 客户端，则需先确认 PHY Link/ARP/DHCP，再初始化 MQTT 会话并处理 lwIP 超时错误。",
            cmds,
        )
        tls = B(
            f"{model_txt} 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART=\"SSL\" 或 MQTT SSL 配置），"
            f"主控负责时间同步、证书槽位配置与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手。",
            base_pins,
            ["USART_CR1", "USART_CR2", "USART_CR3", "USART_BRR", uart_sr, "USART_RDR/USART_TDR",
             "DMA_ISR/DMA_CCR（USART RX DMA）", "GPIO 输出/模式配置寄存器（模组 EN/STATE，按系列 RM）",
             "RTC_CR/RTC_TR（时间源/低功耗时钟，按系列）", "RCC_APB2ENR/RCC_APB1ENR（USART 时钟）"],
            ["HAL_UART_Init()", "HAL_UART_Transmit()", "HAL_UART_Receive_IT()", "HAL_UART_Receive_DMA()",
             "HAL_GetTick()", "AT+CIPSTART=\"SSL\",\"host\",443", "AT+CIPSSLCONF?",
             "AT+CIPSSLCONF=0", "AT+CIPSEND", "AT+CIPCLOSE"],
            ["AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存）", "TLS 握手失败（CA 链/主机名/设备时间不同步）",
             "证书过期或未配置 SNI", "模组证书槽位不足（旧证书未释放）", "熵源/时间未就绪导致随机数异常",
             "TLS 会话内存不足导致模组重启", "TLS alert handshake_failure（版本/套件不兼容）",
             "未等 SSL 建连完成即发送业务数据"],
            "外接 AT 模组 TLS 方式需先同步系统时间（SNTP 或 RTC）并配置 CA/主机名/SNI，使用 AT+CIPSTART=\"SSL\" 连接 443/8883；"
            "握手失败优先核对证书有效期、CA 链、主机名与 broker 端口，不要关闭证书校验绕过；TLS 会话占用模组内存，按需要释放旧证书并限制并发连接；"
            "若采用内置 ETH/W5500 + mbedTLS，则把 CA 证书解析到 mbedtls_x509_crt、配置 SSL 上下文与随机数/时间回调，并注意 RAM/栈占用。",
            cmds,
        )
        network = B(
            f"{model_txt} 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；"
            f"主控用 {sdk0} HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。",
            base_pins,
            ["USART_CR1", "USART_CR2", "USART_CR3", "USART_BRR", uart_sr, "USART_RDR/USART_TDR",
             "DMA_ISR/DMA_CCR/USART_RDR（RX DMA 环形缓冲）", "GPIO 输出/模式配置寄存器（模组 EN/STATE，按系列 RM）",
             "EXTI_IMR（模组事件/INT 输入）", "SPI_CR1/SPI_SR/SPI_DR（W5500 备选路径）"],
            ["HAL_UART_Init()", "HAL_UART_Transmit()", "HAL_UART_Receive_IT()", "HAL_UART_Receive_DMA()",
             "HAL_UART_AbortReceive_IT()", "HAL_GPIO_EXTI_Callback()", "HAL_GetTick()",
             "AT+CIPMUX=1", "AT+CIPSTART=0,\"TCP\",\"host\",port", "AT+CIPSEND=0,len", "AT+CIPCLOSE=0", "AT+CIFSR"],
            ["AT+CIPSTART ERROR（连接数满/协议端口错/网络未就绪）", "AT+CIPSEND ERROR（长度超限或未连接）",
             "+IPD 帧长度解析错导致数据错位", "多连接 ID 混用（CIPMUX/连接号未对应）",
             "AT 应答超时（模组忙/串口任务阻塞）", "心跳超时未重连（NAT 表老化）",
             "DMA 环形缓冲溢出/覆盖（未双缓冲或未更新 tail）", "USART 噪声导致 OE/FE 错误（地线/电平）"],
            "USART AT 网关需环形缓冲与命令队列，+IPD 长度严格按十六进制解析并绑定连接 ID，DMA 接收用半满/全满双缓冲或 IDLE 中断；"
            "TCP 长连接配置 Keepalive 或应用心跳，断线按指数退避重连并重建 MQTT/TLS；若走 SPI W5500+LwIP，则先查 PHY Link、ARP、DHCP 与 pbuf/描述符，"
            "再用 ping/tcpdump/日志定位；USART 与 W5500 共用 DMA/中断时统一分配优先级与临界区保护。",
            cmds,
        )
    else:
        mqtt = B(
            f"{model_txt} 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，{sdk0} 提供 ETH/PHY 与 HAL 时基；"
            +("MP1 的 A7 Linux 侧可用 mosquitto_pub/mosquitto_sub 与 paho-mqtt，M4 经 RPMsg 协作。" if is_mp1 else "内置 ETH 的型号由 LwIP MQTT 客户端承载。"),
            dedup(base_pins[:10] + ["LwIP netif/MQTT 会话缓冲（内存池配置）", "eth0/板载 PHY 或 W5500 Socket 状态"], 14),
            ["ETH_MACCR/ETH_DMABMR（ETH 系列）", "ETH_DMATDLAR/ETH_DMARDLAR（TX/RX 描述符）",
             "ETH_DMASR（收发状态与错误）", "LwIP pbuf/memp/ TCP_SND_BUF 配置（menuconfig）",
             "RCC_AHB1ENR（ETH/DMA 时钟）", "USART_CR1/USART_BRR（调试串口）",
             "RTC_CR/RTC_ISR（时间戳/低功耗唤醒）", "GPIO 输出/模式配置寄存器（PHY 复位/中断，按系列 RM）"],
            ["MX_LWIP_Init()", "tcpip_init()", "netif_add()", "ethernetif_init()", "netif_set_up()", "dhcp_start()",
             "mqtt_client_new()", "mqtt_client_connect()", "mqtt_publish()", "mqtt_subscribe()", "mqtt_input()",
             "mqtt_client_disconnect()", "mqtt_unsubscribe()"],
            ["DHCP 超时未获 IP（netif 未 start/网线或 PHY Link Down）", "MQTT 连接超时（路由/防火墙/broker 端口）",
             "MQTT CONNACK 0x05（认证/ACL 拒绝）", "MQTT CONNACK 0x02（Client ID 非法）",
             "lwIP ERR_MEM（pbuf/TCP 发送缓冲不足）", "ERR_CONN/ERR_TIMEOUT（对端关闭/网络断）",
             "Keep Alive 超时（任务阻塞/系统时基不准）", "TLS 会话与 MQTT 同时占用导致 RAM 不足",
             "MAC 地址为全 0 或冲突（未配置 ETH MAC）"],
            "内置 ETH 的 STM32 先完成 PHY 复位、REF_CLK 50 MHz、MDIO 读写与自协商，再初始化 LwIP netif 与 DHCP/静态 IP；"
            "MQTT 客户端需处理 CONNACK、PUBACK、重连退避与 Keep Alive，主题层级用 +/# 通配符时校验权限；"
            +("LwIP 内存池与 TCP_SND_BUF 决定吞吐和大包能力，TLS 会显著增加 RAM/栈占用；按并发会话裁剪配置并复用连接。" + ("MP1 的 Linux 侧可直接用 mosquitto/paho 并保留 M4 协处理职责。" if is_mp1 else "")),
            cmds,
        )
        tls = B(
            f"{model_txt} 在 LwIP 上使用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，{sdk0} 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；"
            +("MP1 的 A7 Linux 侧用 OpenSSL/curl，M4 侧可运行 mbedTLS 并经 RPMsg 协作。" if is_mp1 else "内置 ETH 的型号按 LwIP + mbedTLS 配置证书与握手。"),
            dedup(base_pins[:10] + ["mbedTLS SSL 配置/证书链/熵源（RAM 预算）", "硬件加密加速（AES/SHA/RSA，按型号与 STM32Cube 配置）"], 14),
            ["ETH_MACCR/ETH_DMABMR（ETH 系列）", "ETH_DMASR（收发状态）", "RNG_CR/RNG_SR（硬件随机数，按型号）",
             "CRYP/AES/SHA 寄存器（按系列与 ST 加密库配置）", "FLASH_ACR/OPTION 字节（读保护/安全启动相关，按系列）",
             "USART_CR1/USART_BRR（调试串口）", "RTC_CR/RTC_TR（时间戳/HTTPS 证书校验时间）",
             "GPIO 输出/模式配置寄存器（PHY 复位/中断，按系列 RM）"],
            ["mbedtls_ssl_init()", "mbedtls_ssl_config_init()", "mbedtls_ssl_config_defaults()", "mbedtls_x509_crt_parse()",
             "mbedtls_ssl_setup()", "mbedtls_ssl_set_hostname()", "mbedtls_ssl_set_bio()",
             "mbedtls_ssl_handshake()", "mbedtls_ssl_write()", "mbedtls_ssl_read()",
             "mbedtls_ssl_close_notify()", "tcpip_init()/netif_add()（LwIP 侧）"],
            ["mbedtls_ssl_handshake 返回 -0x2700（证书校验失败/CA 链或时间）", "mbedtls_x509_crt_parse 返回 -0x2180（PEM/DER 格式错）",
             "证书过期或 RTC 时间未同步（NotBefore/NotAfter）", "主机名不匹配（未设 hostname/SNI 或 SAN 不一致）",
             "RAM/栈不足导致握手失败（mbedTLS 缓冲/并发会话过多）", "熵源未就绪/RNG 初始化失败（TRNG 时钟未使能）",
             "DTLS 超时重传（UDP 丢包/MTU 分片）", "TLS 版本/套件与 broker 不兼容（仅 1.2/1.3）",
             "硬件加密加速未配置导致握手慢（时钟/库配置）"],
            "STM32 上 mbedTLS 需提供 CA 证书链、主机名与时间源（RTC 或 SNTP），配置各缓冲后调用 handshake，失败时用 mbedtls_strerror 看具体错误并先查证书/时间/主机名；"
            "生产环境禁止关闭证书校验，双向 mTLS 需客户端证书与私钥并保护密钥；TLS 占用 RAM/栈，按并发会话裁剪配置并复用连接；"
            +("内置 ETH/W5500 的 TCP 传输需保证 netif 已 UP；按 RTOS/主机资源评估 TLS 并发。" + ("MP1 的 A7 Linux 侧可用 openssl s_client/curl 验证，M4 侧按 RTOS 资源单独评估。" if is_mp1 else "")),
            cmds,
        )
        network = B(
            f"{model_txt} 在 LwIP netif 上使用 BSD socket API（TCP/UDP/DHCP/DNS），"
            f"{sdk0} 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令。" + ("MP1 的 A7 Linux 侧直接用 Linux socket/ip/ss 工具，M4 侧经 RPMsg 协作。" if is_mp1 else ""),
            dedup(base_pins[:10] + ["LwIP netif/pbuf/memp 配置与 DHCP/静态 IP 参数", "eth0/PHY Link、ARP 表与路由表"], 14),
            ["ETH_MACCR/ETH_DMABMR（ETH 系列）", "ETH_DMATDLAR/ETH_DMARDLAR", "ETH_DMASR（收发错误）",
             "LwIP netif/pbuf/memp/TCP_SND_BUF（menuconfig/头文件配置）", "RCC_AHB1ENR（ETH/DMA 时钟）",
             "USART_CR1/USART_BRR（调试串口）", "GPIO 输出/模式配置寄存器（PHY 复位/中断，按系列 RM）", "SYSCFG_PMC（RMII 选择，按系列）"],
            ["netif_add()", "netif_set_default()", "netif_set_up()", "dhcp_start()", "tcpip_init()",
             "socket()", "bind()", "listen()", "accept()", "connect()", "send()", "recv()", "setsockopt()", "poll()"],
            ["lwIP netif 未 UP（PHY Link Down/DHCP 超时）", "ERR_MEM（pbuf/memp/TCP 发送缓冲不足）",
             "ERR_CONN/ERR_ABRT（对端关闭或 RST）", "ERR_TIMEOUT（路由/ARP/防火墙）", "ERR_IF（网卡未初始化/接口错）",
             "connect 返回 ECONNREFUSED（端口未监听）", "DHCP 未获 IP（无 DHCP 服务/网线/PHY 地址）",
             "DNS 解析失败（未配置 DNS/网关）", "HardFault（描述符对齐/缓存维护/空指针）"],
            "LwIP 网络调试按 PHY Link → MAC/描述符 → ARP → IP/DHCP → 路由/DNS → TCP/UDP 应用的顺序排查；"
            "RMII 的 50 MHz REF_CLK、PHY 地址与复位时序先确认，带 D-Cache 的系列需维护描述符/缓冲缓存一致性；"
            +("socket 缓冲区与 pbuf 内存池按吞吐配置，非阻塞 socket 配合 poll/select 与超时，长连接加 Keepalive/心跳。" + ("MP1 的 A7 Linux 侧用 ip/ss/tcpdump/iperf3 验证，M4 与 A7 共享资源经 RPMsg 划分。" if is_mp1 else "")),
            cmds,
        )
    return {"wifi": wifi, "ble": ble, "ethernet": eth, "thread": thread, "lorawan": lorawan,
            "mqtt": mqtt, "tls": tls, "network": network}


# ===================================================================== 3. RP2040 / RP2350
def _rp_build(key, variant, meta, d):
    label = meta["label"]
    sdk = meta["sdk"]
    sdk0 = sdk.split(" / ")[0]
    docv = meta["docver"].split(" / ")[0]
    is_2350 = key == "rp2350"
    board_name = "Pico 2 W" if is_2350 else "Pico W"
    non_w = "Pico 2" if is_2350 else "Pico"
    wifi_int = bool(d["wifi"])
    ble_int = bool(d["ble"])
    rp_tag = (f"RP2350（{variant}）" if is_2350 else f"RP2040（{variant}）") if variant else label
    supp = (f"{rp_tag} 由 {sdk0} 与 {docv} 定义；{board_name} 板载 CYW43439 提供 2.4 GHz Wi-Fi 与 BLE（经 SPI/PIO 与天线），"
            f"其余非 W 板卡无片内无线，需 UART/SPI 外接 ESP-AT/W5500/SX1262 模组；以太网/Thread/LoRaWAN 均按外接模组口径。")
    base_pins = dedup([
        "GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用）",
        "GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器）",
        "GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配）",
        "GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用）",
        "GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择）",
        "GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT）",
        "GPIO18/GPIO19（I2C1 SDA/SCL 或 UART1，4.7k 上拉）",
        "GPIO22（PIO0 自定义时序/WS2812，按板级）",
        f"GPIO23/GPIO24/GPIO25/GPIO29：{board_name} 板载 CYW43439 无线占用（非 W 板卡才可作普通 IO，按官方 {board_name} pinout）",
        "GPIO26–GPIO29（ADC0–ADC3 模拟输入，按板卡封装）",
        "BOOTSEL 按键（UF2 引导模式）与 SWDIO/SWCLK（调试）",
        "3V3/VSYS/VBUS/GND（CYW43439 与模组峰值电流需 3.3V 余量与 10uF+100nF 去耦）",
        f"ANT 2.4 GHz 天线（{board_name} 板载 50 Ω 匹配；外接模组用 IPEX/SMA 并保证净空）",
        "USB Micro/Type-C 口（USB CDC 串口与供电，按板卡）",
    ], 17)
    if is_2350:
        base_pins = dedup(base_pins + [
            "RP2350B 封装额外 GPIO30–GPIO47（按封装与板级引出，RP2350A 仅 GPIO0–29）",
            "HSTX 差分输出（GPIO12–GPIO19 复用，按具体板卡功能取舍）",
        ], 19)
    else:
        base_pins = dedup(base_pins + ["Pico 40-pin 排针（GPIO0–22、26–28 与 3V3/VSYS/VBUS/GND 按官方 pinout）"], 18)
    # 避免在 rp2350 页出现 RP2040、在 rp2040 页出现 RP2350：base_pins 未引用对侧系列名
    cmds_extra = [
        f"cmake -G Ninja -B build -DPICO_BOARD={'pico2_w' if is_2350 else 'pico_w'} -DPICO_SDK_PATH=$PICO_SDK_PATH",
        "ninja -C build", "picotool info -a build/app.uf2", "picotool load -x build/app.uf2",
        "screen /dev/ttyACM0 115200",
    ]
    cmds = meta_cmds(meta, cmds_extra, 16)
    # 域字段辅助
    cyw_common_regs = ["SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动）",
                       "PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO）",
                       "DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运）",
                       "IO_BANK0_GPIOx_CTRL（引脚功能/中断）", "PADS_BANK0_GPIOx（上下拉/驱动强度）",
                       "CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI/UART/PIO 时钟与复位）",
                       "UART0_UARTCR/UARTIBRD/UARTFBRD/UARTLCR_H/UARTFR/UARTDR（AT 模组串口）",
                       "SYSTIMER 时基与 alarm（超时/重连，按 Datasheet）"]
    if is_2350:
        cyw_common_regs = [x.replace("SYSTIMER 时基与 alarm（超时/重连，按 Datasheet）",
                                     "POWMAN 电源管理与 OTP 配置（安全启动/低功耗，按 RP2350 Datasheet）") for x in cyw_common_regs]
    # Wi-Fi
    if wifi_int:
        wifi = B(
            f"{rp_tag} 的 {board_name} 板载 CYW43439 2.4 GHz Wi-Fi（STA/AP 按 pico-sdk cyw43_arch 支持），"
            f"通过 SPI/PIO 与 RP 芯片连接，LwIP 由 cyw43_arch 集成；非 W 板卡无此芯片，必须改用外接 ESP-AT 模组。",
            base_pins,
            cyw_common_regs,
            ["cyw43_arch_init()", "cyw43_arch_enable_sta_mode()", "cyw43_arch_wifi_connect_timeout_ms()",
             "cyw43_arch_lwip_begin()", "cyw43_arch_lwip_end()", "cyw43_arch_poll()",
             "cyw43_arch_gpio_put()", "cyw43_arch_disable_sta_mode()", "dhcp_client_...（按 lwIP 配置）",
             "cyw43_wifi_link_status()", "cyw43_arch_wifi_scan_start()"],
            ["cyw43_arch_init 返回非 0（CYW43439 未检测/固件缺失/SPI 引脚冲突）", "cyw43_arch_wifi_connect_timeout_ms 返回非 0（连接超时/密码/信号）",
             "DHCP 未获取地址（未在 cyw43_arch_lwip_begin 保护下访问 lwIP 或热点无 DHCP）", "Wi-Fi 频繁断线（供电跌落/天线净空/AP 漫游）",
             "GPIO23/24/25/29 被用户程序占用导致 CYW43439 SPI 通信失败", "吞吐低（未调用 cyw43_arch_poll 或主循环阻塞）",
             f"{board_name} 板载 LED 使用 WL_GPIO0 而非普通 GPIO，控制方式错误", "AP 模式客户端无法获取 IP（DHCP server 未配置）",
             "与 BLE 同时工作争用 CYW43439/2.4 GHz 射频（按 SDK 共存配置）"],
            f"{board_name} 的 CYW43439 占用 GPIO23/24/25/29 与板载天线，用户代码不得再把这些引脚分配给其他外设；"
            f"初始化顺序为 cyw43_arch_init → enable_sta_mode → wifi_connect_timeout_ms，访问 lwIP 前后用 cyw43_arch_lwip_begin/end 保护，主循环周期调用 cyw43_arch_poll；"
            f"非 W 板卡没有 CYW43439，需用 UART AT 或 SPI W5500 方案；Wi-Fi 连接失败先查天线净空、3.3V 供电、AP 2.4 GHz 兼容与密码/信号。",
            cmds,
        )
    else:
        wifi = B(
            f"{rp_tag} 为非 W 板卡或外接方案：经 UART0/UART1 连接 ESP-AT Wi-Fi 模组（3.3V TTL，TX/RX 交叉共地），"
            f"主控用 pico-sdk UART API 发 AT+CWMODE/CWJAP/CIPSTART 并解析响应；不调用 cyw43_arch 或片内无线 API。",
            base_pins,
            cyw_common_regs[:7] + ["GPIOx 上拉/中断配置（IO_BANK0/PADS_BANK0，模组 EN/STATE）"],
            ["uart_init()", "uart_puts()", "uart_getc()", "uart_is_readable()", "gpio_init()", "gpio_set_dir()",
             "gpio_put()", "gpio_get()", "gpio_set_irq_enabled_with_callback()", "AT+CWMODE=1",
             "AT+CWJAP=\"ssid\",\"password\"", "AT+CIPSTART=\"TCP\",\"host\",port"],
            ["AT+CWJAP 返回 FAIL（SSID/密码/信号/2.4 GHz 兼容）", "AT 无响应（TX/RX 反接、波特率、共地或电平）",
             "AT ERROR（固件命令集不匹配/未以 CRLF 结尾）", "UART RX 溢出（轮询太慢或未用中断/缓冲）",
             "模组供电跌落导致重启（射频峰值电流）", "GPIO 与 SPI0/UART0 复用冲突（未按 pinout 选脚）",
             "模组天线净空不足导致 RSSI 低", "5V 模组直连 3.3V GPIO 损坏引脚"],
            "非 W 板卡外接 ESP-AT 模组时 UART0（GPIO0/1）或 UART1（GPIO14/15 等）TX/RX 交叉并共地，先以 115200 8N1 验证 AT 返回 OK；"
            "ESP-AT 模组 EN 引脚 RC 复位并预留启动时间，AT 命令用 CRLF，响应行缓冲解析；模组 3.3V 供电留 500 mA 峰值余量并加 100nF+10uF；"
            "若同时使用 SPI0 W5500 或 SX1262，确认 GPIO 分配不与 UART/板载 LED/无线占用冲突。",
            cmds,
        )
    # BLE
    if ble_int:
        ble = B(
            f"{rp_tag} 的 {board_name} 板载 CYW43439 支持 2.4 GHz BLE（pico-sdk 对应版本的 BTstack 示例提供 HCI/GAP/GATT），"
            f"BLE 与 Wi-Fi 共用 CYW43439 与板载天线，需按 SDK 版本确认共存与协议栈资源；非 W 板卡需外接 BLE 模组。",
            base_pins,
            cyw_common_regs + ["BTstack 运行时与 HCI 缓冲（BTstack 配置，按 pico-sdk 示例）"],
            ["cyw43_arch_init()", "btstack_run_loop_init()", "hci_power_control(HCI_POWER_ON)",
             "gap_advertisements_set_params()", "gap_advertisements_enable()", "gap_discoverable_control()",
             "att_db_util_add_service_uuid16()", "att_db_util_add_characteristic_uuid16()",
             "att_db_util_hash()", "btstack_run_loop_execute()", "gap_advertisements_set_data()"],
            ["BLE 初始化失败（BTstack/pico-sdk 版本不含 CYW43439 BLE 支持或未初始化 cyw43_arch）",
             "hci_power_control 后无事件（CYW43439 固件/SPI 引脚冲突/供电）", "广播不可见（未设广播数据或未启用可连接标志）",
             "GATT 服务注册失败（属性表顺序/长度超限）", "连接断开（连接间隔/监督超时或射频共存）",
             "与 Wi-Fi 同时启用导致内存不足或吞吐下降（SDK 配置/共享射频）", "GPIO23/24/25/29 被占用导致 CYW43439 通信失败",
             "板载 LED 用 WL_GPIO0 而非普通 GPIO，误当 BLE 状态引脚"],
            f"{board_name} 的 BLE 与 Wi-Fi 共用 CYW43439 与天线，BLE 协议栈使用 pico-sdk 的 BTstack 示例，需先 cyw43_arch_init 再启动 BTstack HCI；"
            f"广播间隔、连接参数与 GATT 属性表按 BTstack 配置并检查内存/属性表长度；GPIO23/24/25/29 被板载无线占用不可复用；"
            f"非 W 板卡需 UART 外接 BLE AT 模组；BLE 连接距离差时先查天线净空、金属遮挡、供电与 2.4 GHz 干扰。",
            cmds,
        )
    else:
        ble = B(
            f"{rp_tag} 为非 W 板卡或外接方案：经 UART 连接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），"
            f"主控 pico-sdk UART 实现 AT 命令队列与事件解析，不调用片内无线或 BTstack 控制器。",
            base_pins,
            cyw_common_regs[:7] + ["GPIOx 上下拉/中断（IO_BANK0/PADS_BANK0，模组 EN/STATE）"],
            ["uart_init()", "uart_puts()", "uart_getc()", "uart_is_readable()", "gpio_init()", "gpio_set_dir()",
             "gpio_put()", "gpio_set_irq_enabled_with_callback()", "AT+BLEINIT", "AT+BLEADVSTART",
             "AT+BLEGATTSNTFY", "AT+BLEADVSTOP"],
            ["BLE 模组 AT 无响应（TX/RX/波特率/共地）", "AT 返回 ERROR（模组命令集不匹配）",
             "广播停止后未重开（连接结束状态未处理）", "UART 接收轮询丢字节（未用中断/环形缓冲）",
             "模组供电跌落导致重启（射频峰值电流）", "STATE/INT 引脚未配置上拉/去抖",
             "广播数据超 31 字节（AD Structure 长度限制）", "5V 模组直连 3.3V GPIO 损坏引脚"],
            "非 W 板卡外接 BLE AT 模组时 UART TX/RX 交叉共地，AT 命令 CRLF 结尾并等待 OK/ERROR；广播、连接与 GATT 通知由模组协议栈完成，"
            "主控保存连接状态并在断线后重开广播；模组 EN/STATE 接 GPIO/中断并做去抖，3.3V 供电加 100nF+10uF 与峰值余量；"
            "BLE 广播数据按 AD Structure 组织且不超过 31 字节（扩展广播按模组支持），天线净空按模组规格书。",
            cmds,
        )
    # Ethernet 外接 W5500
    eth = B(
        f"{rp_tag} 无内置以太网 MAC，本表按 SPI0（GPIO6–9）外接 W5500 以太网控制器，由 pico-sdk SPI + GPIO 访问 W5500 Socket 寄存器，"
        f"LwIP 可通过 W5500 驱动或应用层 Socket 封装接入；CS/INT/RST 独立 GPIO。",
        base_pins,
        ["SPI0_SSPCR0/SSPSR/SSPDR/SSPDMACR", "GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，按板级分配）",
         "IO_BANK0_GPIOx_CTRL/PADS_BANK0_GPIOx（CS/INT/RST 与上下拉）", "DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT",
         "CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI0 时钟/复位）", "W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR",
         "W5500 SIPR/RTR/RCR", "W5500 Sn_TX_FSR/Sn_RX_RSR"],
        ["spi_init()", "spi_set_baudrate()", "spi_write_blocking()", "spi_read_blocking()", "gpio_init()",
         "gpio_set_dir()", "gpio_put()", "gpio_get()", "gpio_set_irq_enabled_with_callback()",
         "gpio_acknowledge_irq()", "W5500 Sn_CR 写寄存器（Socket 打开/连接/发送）"],
        ["W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错）", "SPI0 时钟/模式不对导致读写错位（CPOL/CPHA/波特率）",
         "W5500 复位未完成或 PHY Link Down（网线/变压器）", "Socket 打开失败（Sn_CR 未清/端口被占用）",
         "Sn_IR 中断未清导致反复进 ISR（未写 1 清标志）", "TCP 连接超时（ARP 失败/对端未监听/路由）",
         "GPIO6–9 与板载无线/其他外设冲突（未按 pinout 规划）", "W5500 3.3V 供电不足或去耦不足"],
        "Pico 系列 SPI0 使用 GPIO6–9（SCK/MISO/MOSI/CS，按官方 pinout 与板级确认），SPI 模式 0 先以 10–20 MHz 验证 W5500 版本寄存器再提高；"
        "W5500 CS 事务全程拉低、INT 接 GPIO 边沿中断并清 Sn_IR，RST 复位后等待 PHY Link；网络参数写 SIPR/子网/网关与 Socket 端口/模式；"
        "LwIP 接入时需实现 W5500 驱动与 netif 并保证收包中断/轮询及时，非 W 板卡若使用 GPIO23/24/25/29 的 SPI 引脚需避开板载无线占用（按板卡）。",
        cmds,
    )
    # Thread 外接
    thread = B(
        f"{rp_tag} 无内置 IEEE 802.15.4，本表按 UART/SPI 外接 802.15.4/Thread 模组扩展，主控用 pico-sdk UART/SPI + GPIO 解析 AT 或自定义帧；"
        f"也可在带 USB 主机的 Linux 主机侧接 802.15.4 协调器做边界路由器，本页以主控外接模组口径。",
        base_pins,
        cyw_common_regs[:7] + ["外接 802.15.4 模组 UART TX/RX/GND、EN/RESET/STATE 接线点"],
        ["uart_init()", "uart_puts()", "uart_getc()", "uart_is_readable()", "spi_init()", "spi_write_blocking()",
         "spi_read_blocking()", "gpio_init()", "gpio_put()", "gpio_set_irq_enabled_with_callback()",
         "AT+JOIN", "AT+STATE", "AT+SEND"],
        ["模组 AT 无响应（TX/RX/波特率/共地）", "入网失败（PAN ID/Channel/Master Key/边界路由器不匹配）",
         "AT 返回 ERROR（命令集/参数格式）", "UART RX 缓冲溢出（事件行过长/轮询慢）",
         "模组 NVM 未保存导致重启掉网", "模组供电跌落（射频峰值电流）",
         "边界路由器前缀/防火墙阻断 IPv6", "SPI 模组 CS/时钟模式不匹配"],
        "非 W 板卡外接 802.15.4/Thread 模组时，UART TX/RX 交叉共地并先验证 AT/帧协议，Thread 入网参数需与边界路由器一致（Channel/PAN ID/Master Key），"
        "入网后保存网络参数并处理父节点切换；模组 3.3V 供电加 100nF+10uF 与峰值余量；若用 SPI 模组则确认 SPI 模式/CS/中断与 DMA 缓冲；"
        "若使用带无线板卡做网关，需明确主控仅通过串口/网络与模组通信，不把外接 802.15.4 能力写成片内。",
        cmds,
    )
    # LoRaWAN 外接 SX1262
    lorawan = B(
        f"{rp_tag} 无内置 Sub-GHz 射频，本表按 SPI0/SPI1 外接 SX1262/SX1276 LoRa 模组，主控负责 SPI 事务、RESET/BUSY/DIO1 时序与定时调度，"
        f"可运行 LoRaWAN 协议栈或使用 AT 固件模组；天线 50 Ω 匹配与净空按模组规格书。",
        base_pins,
        ["SPI0_SSPCR0/SSPSR/SSPDR/SSPDMACR", "GPIO6–GPIO9 或 GPIO10–GPIO13（SPI0/SPI1 接 SX1262）",
         "IO_BANK0_GPIOx_CTRL/PADS_BANK0_GPIOx（CS/RESET/BUSY/DIO1）", "DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT",
         "CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI 时钟/复位）", "SX1262 SetStandby/SetRfFrequency/SetTx/SetRx 命令",
         "SX1262 SetPacketParams/SetModulationParams/SetDioIrqParams", "SX1262 GetIrqStatus/ClearIrqStatus/SetPaConfig"],
        ["spi_init()", "spi_set_baudrate()", "spi_write_blocking()", "spi_read_blocking()", "gpio_init()",
         "gpio_set_dir()", "gpio_put()", "gpio_get()", "gpio_set_irq_enabled_with_callback()",
         "gpio_acknowledge_irq()", "add_alarm_in_ms()", "AT+JOIN", "AT+SEND"],
        ["SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电）", "SX1262 BUSY 常高（复位时序/晶振/供电）",
         "DIO1 中断不触发（IRQ 映射未配置/GPIO 中断未清）", "LoRaWAN Join 失败（频段/AppKey/网关/天线）",
         "发送占空比超限或 RX1/RX2 错过（定时器/alarm 误差）", "发射瞬时欠压复位（3.3V 峰值电流不足）",
         "天线驻波/净空差导致距离短", "SPI0 与 W5500/其他外设共用 CS 冲突（未独立片选）"],
        "Pico 系列外接 SX1262 时 SPI 模式 0、时钟先低后高验证，RESET 拉低保持再释放并等待 BUSY 变低，DIO1 接 GPIO 边沿中断并清 IRQ；"
        "LoRaWAN OTAA 入网后保存 DevAddr/会话密钥，Class A 上行后开 RX1/RX2，发送间隔受地区占空比与空中时间约束；"
        "3.3V 供电加 100nF+10uF 与发射峰值余量，天线 50 Ω 匹配并远离金属/电池；若用 AT 模组则按 UART CRLF 状态机处理。",
        cmds,
    )
    if wifi_int:
        mqtt = B(
            f"{rp_tag} 在 {board_name} 的 CYW43439 + LwIP 上运行 MQTT 客户端（lwIP mqtt API 或 MQTT 库），"
            f"通过 cyw43_arch 管理 Wi-Fi 连接与 lwIP 轮询；非 W 板卡改用外接 ESP-AT 的 MQTT AT 指令。",
            base_pins,
            cyw_common_regs[:7] + ["LwIP pbuf/memp/MQTT 会话缓冲（内存配置，按 pico-sdk/lwIP 版本）"],
            ["cyw43_arch_init()", "cyw43_arch_enable_sta_mode()", "cyw43_arch_wifi_connect_timeout_ms()",
             "cyw43_arch_lwip_begin()", "cyw43_arch_lwip_end()", "cyw43_arch_poll()", "mqtt_client_new()",
             "mqtt_client_connect()", "mqtt_publish()", "mqtt_subscribe()", "mqtt_input()", "mqtt_live()"],
            ["MQTT 连接超时（Wi-Fi 未连接/DNS/路由/防火墙）", "MQTT CONNACK 0x05（用户名密码/ACL 拒绝）",
             "MQTT CONNACK 0x02（Client ID 被拒绝）", "MQTT Keep Alive 超时断线（主循环阻塞未调用 cyw43_arch_poll）",
             "lwIP ERR_MEM（pbuf/TCP 发送缓冲不足）", "发布负载超 MQTT 缓冲/未处理分片（大包）",
             "订阅回调未处理（未调用 mqtt_input 或回调阻塞）", "Wi-Fi 断线后 MQTT 未重连（未处理 link status）"],
            f"{board_name} 的 MQTT 运行在 CYW43439 + LwIP 之上，必须先 cyw43_arch_init/enable_sta_mode/连接 Wi-Fi，再初始化 MQTT 客户端并周期调用 cyw43_arch_poll；"
            "访问 lwIP 的临界区用 cyw43_arch_lwip_begin/end 保护，主题层级与 QoS 按业务配置，Keep Alive 超时要检测并重连；"
            "MQTT over TLS 走 8883 并配置 CA/主机名校验；非 W 板卡用外接 ESP-AT 的 AT+MQTT* 指令，不要把 MQTT 客户端 API 与 cyw43 混用。",
            cmds,
        )
        tls = B(
            f"{rp_tag} 在 {board_name} 的 CYW43439 + LwIP 上使用 mbedTLS（pico-sdk 提供 mbedtls 库或 altcp_tls）实现 TLS 1.2/1.3，"
            f"证书与时间源由应用提供；非 W 板卡改用外接 AT 模组的 SSL 终端。",
            base_pins,
            cyw_common_regs[:7] + ["mbedTLS SSL 配置/CA 证书/熵源缓冲（RAM/栈预算）"],
            ["cyw43_arch_init()", "cyw43_arch_enable_sta_mode()", "cyw43_arch_wifi_connect_timeout_ms()",
             "cyw43_arch_lwip_begin()", "cyw43_arch_lwip_end()", "mbedtls_ssl_init()", "mbedtls_ssl_config_init()",
             "mbedtls_ssl_config_defaults()", "mbedtls_x509_crt_parse()", "mbedtls_ssl_setup()",
             "mbedtls_ssl_set_hostname()", "mbedtls_ssl_set_bio()", "mbedtls_ssl_handshake()",
             "mbedtls_ssl_write()/mbedtls_ssl_read()"],
            ["mbedtls_ssl_handshake 返回 -0x2700（CA/主机名/时间校验失败）", "mbedtls_x509_crt_parse 返回 -0x2180（证书格式错）",
             "证书过期或系统时间未设置", "主机名不匹配/未设置 SNI（set_hostname 缺失）",
             "RAM/栈不足导致握手失败（证书链/会话缓冲大）", "TLS 内存分配失败（mbedtls_calloc 失败）",
             "TLS 握手后未通过 cyw43_arch_lwip_begin 保护访问 lwIP", "TLS 版本/套件与服务器不兼容（1.2/1.3）",
             "非 W 板卡 AT 模组 SSL 返回 ERROR（命令/证书槽位）"],
            f"{board_name} 的 mbedTLS 运行在 CYW43439 + LwIP 上，先初始化 cyw43_arch 并连接 Wi-Fi，再解析 CA 证书、设置 hostname/SNI 与 bio，最后握手；"
            "握手错误用 mbedtls_strerror 定位，常见为 -0x2700 证书/时间/主机名；生产禁止跳过证书校验，双向 mTLS 配客户端证书并保护私钥；"
            "TLS 占 RAM/栈较大，按会话数裁剪配置；非 W 板卡对外接 AT 模组配置 SSL 与证书槽位，先同步时间再发起 TLS 连接。",
            cmds,
        )
        network = B(
            f"{rp_tag} 在 {board_name} 的 CYW43439 + LwIP 上使用 BSD socket API 实现 TCP/UDP/HTTP，"
            f"pico-sdk cyw43_arch 提供 Wi-Fi 与 lwIP 集成；非 W 板卡使用 UART AT 模组或 SPI W5500 方案。",
            base_pins,
            cyw_common_regs[:7] + ["LwIP netif/pbuf/memp/TCP_SND_BUF（配置）", "DHCP/DNS 配置与 lwIP 超时"] ,
            ["cyw43_arch_init()", "cyw43_arch_enable_sta_mode()", "cyw43_arch_wifi_connect_timeout_ms()",
             "cyw43_arch_lwip_begin()", "cyw43_arch_lwip_end()", "cyw43_arch_poll()",
             "socket()", "connect()", "bind()", "listen()", "accept()", "send()", "recv()", "poll()",
             "setsockopt()", "getaddrinfo()"],
            ["socket 返回 -1/EMFILE（lwIP 文件描述符耗尽）", "connect 返回 ETIMEDOUT（路由/ARP/防火墙/信号弱）",
             "connect 返回 ECONNREFUSED（对端端口未监听）", "lwIP ERR_MEM（pbuf/发送缓冲不足）",
             "DHCP 未获取地址（热点无 DHCP/未调用 cyw43_arch_poll）", "DNS 解析失败（未配置 DNS/代理）",
             "TCP 半开连接（未启用 Keepalive/应用心跳）", "select/poll 未加 cyw43_arch_lwip_begin 保护导致崩溃",
             "非 W 板卡 AT +IPD 长度解析错（多连接缓冲）"],
            f"{board_name} 的网络代码通过 cyw43_arch + lwIP 工作，初始化 Wi-Fi 后主循环需持续调用 cyw43_arch_poll 推进驱动与 DHCP，访问 lwIP/socket 的临界区按 SDK 要求保护；"
            "TCP Keepalive 探测半开连接，应用仍要有心跳与超时重连；大块发送关注 pbuf/memp 与 TCP_SND_BUF；调试按 DHCP/IP/网关/DNS → ARP → TCP 握手顺序排查；"
            "非 W 板卡改用 UART AT 网关时实现 +IPD 长度解析与重连退避，或 SPI W5500 时实现 Socket 寄存器访问与 PHY 排错。",
            cmds,
        )
    else:
        mqtt = B(
            f"{rp_tag} 非 W 板卡无片内 MQTT 协议栈，本表经 UART 外接 ESP-AT 网关执行 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB；"
            f"主控用 pico-sdk UART 实现行缓冲与命令/事件状态机，避免在中断里阻塞解析。",
            base_pins,
            cyw_common_regs[:7] + ["ESP-AT 模组 MQTT 会话与 UART 事件解析缓冲（无片内 MQTT 寄存器）"],
            ["uart_init()", "uart_puts()", "uart_getc()", "uart_is_readable()", "gpio_init()", "gpio_set_dir()",
             "gpio_put()", "gpio_get()", "gpio_set_irq_enabled_with_callback()", "AT+MQTTUSERCFG=0,1,\"client\",\"user\",\"pass\",0,0,\"\"",
             "AT+MQTTCONN=0,\"broker\",1883,0", "AT+MQTTPUB=0,\"topic\",\"payload\",1,0", "AT+MQTTSUB=0,\"topic\",1"],
            ["AT+MQTTCONN 返回 ERROR（broker/端口/认证）", "MQTT CONNACK 0x05（用户名密码/ACL）",
             "MQTT CONNACK 0x02（Client ID 被拒绝）", "Keep Alive 超时（未发 PING/主循环阻塞）",
             "AT+MQTTPUB ERROR（未连接/负载超限）", "UART 行缓冲溢出或丢事件",
             "模组供电跌落重启导致掉线", "订阅消息未解析 +MQTTSUBRECV（事件缓冲不足）"],
            "非 W 板卡经 UART AT 网关运行 MQTT 时，先以 115200 验证 AT OK，再配置 MQTT Client ID/账号/Keep Alive 并连接；发布/订阅等待 OK 与事件行，"
            "使用环形缓冲与超时避免轮询阻塞；断线按指数退避重连，QoS1 处理 PUBACK/重发；MQTT over TLS 走 8883 并配置模组 SSL 证书/时间；"
            "模组 3.3V 供电与天线净空按规格书，GPIO 不与 SPI0/UART 外设冲突。",
            cmds,
        )
        tls = B(
            f"{rp_tag} 非 W 板卡由外接 ESP-AT 模组终止 TLS（AT+CIPSTART=\"SSL\" 或 MQTT SSL 配置），主控负责时间同步、证书槽位配置与重试；"
            f"如果使用 W5500 方案，可在主控运行 mbedTLS，但需评估 RAM/栈与 pico-sdk 库大小。",
            base_pins,
            cyw_common_regs[:7] + ["ESP-AT 模组 SSL 上下文/证书槽位（按 AT 固件命令集）"],
            ["uart_init()", "uart_puts()", "uart_getc()", "uart_is_readable()", "gpio_init()", "gpio_put()",
             "AT+CIPSTART=\"SSL\",\"host\",443", "AT+CIPSSLCONF?", "AT+CIPSSLCONF=0", "AT+CIPSEND", "AT+CIPCLOSE"],
            ["AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存）", "TLS 握手失败（CA/时间/主机名）",
             "证书过期或未设置 SNI", "模组证书槽位不足（旧证书未释放）", "时间未同步导致证书校验失败",
             "TLS 会话内存不足导致模组重启", "TLS alert handshake_failure（套件不兼容）", "未等待建连完成就发送数据"],
            "外接 AT 模组 TLS 需先同步时间并配置 CA/主机名/SNI，使用 AT+CIPSTART=\"SSL\" 连接 443/8883，握手失败先查证书有效期/CA 链/端口；"
            "若在主控上直接跑 mbedTLS，则需配置 CA 证书解析、SSL 上下文与随机数/时间回调，并控制 RAM/栈与并发会话数；"
            "无论哪种方案都不要关闭证书校验，双向 mTLS 需客户端证书与私钥保护，调试抓包用密钥日志或 TLS 代理定位。",
            cmds,
        )
        network = B(
            f"{rp_tag} 非 W 板卡经 UART AT 模组或 SPI W5500 接入 TCP/UDP/HTTP；主控 pico-sdk UART/SPI 轮询或中断配合环形缓冲，"
            f"实现 AT 命令队列、+IPD 解析、超时重连与 Socket 状态机。",
            base_pins,
            cyw_common_regs[:7] + ["SPI0_SSPCR0/SSPSR/SSPDR/SSPDMACR（W5500 备选）",
                                   "ESP-AT +IPD/多连接状态（按 AT 模组命令集）"],
            ["uart_init()", "uart_puts()", "uart_getc()", "uart_is_readable()", "spi_init()", "spi_write_blocking()",
             "spi_read_blocking()", "gpio_init()", "gpio_set_irq_enabled_with_callback()", "AT+CIPMUX=1",
             "AT+CIPSTART=0,\"TCP\",\"host\",port", "AT+CIPSEND=0,len", "AT+CIPCLOSE=0", "AT+CIFSR"],
            ["AT+CIPSTART ERROR（连接数满/端口错/网络未就绪）", "AT+CIPSEND ERROR（长度超限/未连接）",
             "+IPD 长度解析错导致数据错位", "多连接 ID 混用（CIPMUX/连接号不对应）",
             "AT 应答超时（模组忙/主循环阻塞）", "心跳超时未重连（NAT 老化）",
             "UART 缓冲溢出（未用中断/双缓冲）", "SPI W5500 版本寄存器 0x00/0xFF 或 Socket 未打开"],
            "非 W 板卡网络方案二选一：UART AT 网关或 SPI W5500。AT 方案需行缓冲与命令队列，+IPD 长度按十六进制解析并绑定连接 ID，TCP 长连接加 Keepalive/心跳；"
            "W5500 方案需 SPI0 模式 0、CS/INT/RST 独立 GPIO，先查版本寄存器与 PHY Link，再开 Socket 并清 Sn_IR；"
            "调试先确认物理链路与 IP/路由，再查传输层与重连退避；两种方案都不得与板载无线占用的 GPIO/供电预算冲突。",
            cmds,
        )
    return {"wifi": wifi, "ble": ble, "ethernet": eth, "thread": thread, "lorawan": lorawan,
            "mqtt": mqtt, "tls": tls, "network": network}


# ===================================================================== 4. nRF52 / nRF53 / nRF54
def _nrf_build(key, variant, meta, d):
    label = meta["label"]
    sdk = meta["sdk"]
    sdk0 = sdk.split(" / ")[0]
    docv = meta["docver"].split(" / ")[0]
    ble_int = bool(d["ble"])
    thread_int = bool(d["thread"])
    is53 = key == "nrf53"
    is54 = key == "nrf54"
    fam_tag = f"{label}（{variant}）" if variant else label
    if key == "nrf52":
        supp = ("nRF52 系列内置 2.4 GHz BLE 射频；nRF52840/52833 同时支持 802.15.4（Thread/Zigbee），nRF52832/52810 仅 BLE、无 802.15.4；"
                "Wi-Fi/以太网/LoRaWAN 均按 UART/SPI 外接模组口径，不写成片内能力。")
    elif is53:
        supp = ("nRF5340 为双核（应用核 + 网络核）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee），网络核运行无线协议栈，应用核经 IPC 通信；"
                "Wi-Fi/以太网/LoRaWAN 均外接模组。")
    elif is54:
        supp = ("nRF54 系列（nRF54L15/nRF54H20 等）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee，按具体型号 PS），低功耗时基用 GRTC；"
                "Wi-Fi/以太网/LoRaWAN 均外接模组。")
    else:
        supp = f"{label} 的无线能力按具体型号 PS 与 nRF Connect SDK v3.0.x 配置；跨系列表只做对照。"
    # 使用本型号 R02 引脚事实 + 无线/总线重点
    own_pins = [p for p in meta.get("pins", []) if re.search(r"P[01]\.|NFC|SWD|VDD|DEC|晶振|按键|LED|XL", p)]
    base_pins = dedup(own_pins[:8] + [
        "射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池）",
        "NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO）",
        "UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择）",
        "SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择）",
        "TWIM SDA/SCL（4.7k 上拉，按板级引脚选择）",
        "GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择）",
        "SWDIO/SWCLK（调试与烧录保留）",
        "VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚）",
        "外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号）",
    ], 17)
    cmds = meta_cmds(meta, ["west build -p always", "west flash --erase", "nrfjprog --eraseall",
                            "nrfjprog --program build/zephyr/zephyr.hex --verify --reset",
                            "minicom -D /dev/ttyACM0 -b 115200"], 15)
    # 寄存器/接口：按系列隔离 RTC/GRTC、IPC/DPPIC
    nrf_regs = [
        "RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END）",
        "RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1）",
        "RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS）",
        "CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT）",
        "POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR）",
        "UARTE0 使能与波特率（ENABLE/BAUDRATE）",
        "SPIM0 配置与数据（CONFIG/ORC/ENABLE）",
        "TWIM0 使能与地址（ENABLE/ADDRESS）",
        "GPIOTE 通道配置（CONFIG[n]/OUT/IN）",
        "NFCT 任务/事件（TASKS_START/EVENTS_FIELDDETECTED，按型号支持）",
        "USBD 中断与端点（INTEN/EPIN/EPOUT，按型号支持）",
        "RTC0/TIMER0 时基（PRESCALER/CC，按系列 PS）",
    ]
    if is53:
        nrf_regs = [x for x in nrf_regs if "RTC0/TIMER0" not in x] + [
            "RTC0/TIMER0 时基（应用核 PRESCALER/CC，按 nRF53 PS）",
            "IPC 应用核/网络核通信与 DPPIC 通道（按 nRF53 PS）",
            "RADIO_NS/网络核外设访问（应用核经 IPC 请求，按 nRF53 PS）",
        ]
    elif is54:
        nrf_regs = [x for x in nrf_regs if "RTC0/TIMER0" not in x] + [
            "GRTC 全局实时计数器（按 nRF54 系列 PS，低功耗定时唤醒）",
            "LP 域外设与唤醒源（按 nRF54 系列 PS 的分域规则）",
        ]
    # 避免在 nrf54 页出现 nrfx_rtc/nRF5 SDK 等禁用词；本数据不使用
    wifi = B(
        f"{fam_tag} 无片内 Wi-Fi，本表按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，"
        f"主控不运行 Wi-Fi MAC/PHY；{supp.split('；')[0]}。",
        base_pins,
        nrf_regs[:9],
        ["uart_poll_out()", "uart_poll_in()", "device_is_ready()", "gpio_pin_configure()", "gpio_pin_set()",
         "k_sem_take()", "k_sleep()", "AT+CWMODE=1", "AT+CWJAP=\"ssid\",\"password\"", "AT+CIFSR",
         "AT+CIPSTART=\"TCP\",\"host\",port"],
        ["AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）", "UARTE 无响应（TX/RX 交叉、波特率、引脚或共地）",
         "AT ERROR（命令集/CRLF 格式不匹配）", "UARTE 接收溢出（未及时读 RXD 或缓冲不足）",
         "ESP-AT 模组供电跌落（射频峰值电流）", "Zephyr 设备未就绪（device_is_ready 返回 false）",
         "模组 GPIO EN 未按时序释放导致不启动", "5V TTL 直连 nRF GPIO 损坏引脚"],
        "nRF 系列外接 ESP-AT 模组时 UARTE TX/RX 交叉共地，3.3V 电平直连，先确认 115200 8N1 下 AT 返回 OK；"
        "Zephyr 中用设备树 aliases/chosen 指定 uart 节点并检查 device_is_ready，AT 响应按行缓冲与超时解析；"
        "模组 EN 引脚按 RC 复位释放，供电留 500 mA 峰值余量并加 100nF+10uF；外接模组天线净空独立于 nRF 2.4 GHz 天线，避免相互遮挡。",
        cmds,
    )
    if ble_int:
        ble = B(
            f"{fam_tag} 内置 2.4 GHz BLE 射频（{supp}），使用 {sdk0} 的 Zephyr Bluetooth 主机栈与控制器，"
            f"GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计。",
            base_pins,
            nrf_regs,
            ["bt_enable()", "bt_le_adv_start()", "bt_le_scan_start()", "bt_conn_le_create()",
             "bt_conn_le_param_update()", "bt_gatt_service_register()", "bt_gatt_notify()",
             "bt_gatt_exchange_mtu()", "bt_gatt_cb_register()", "bt_conn_disconnect()",
             "bt_le_adv_stop()", "bt_gatt_foreach_attr()"],
            ["NRF_ERROR_INVALID_STATE（RADIO/BLE 控制器未就绪）", "NRF_ERROR_NOT_SUPPORTED（具体型号不支持所选 BLE 特性）",
             "BT 连接失败 -EIO/-ETIMEDOUT（射频/对端/地址类型）", "bt_enable 超时或 HCI 无响应（HFCLK/协议栈/固件）",
             "-ENOMEM（连接对象/GATT 属性/缓冲区不足）", "广播不可见（广播参数/可连接标志/广播数据长度错）",
             "GATT 通知失败（未订阅 CCCD/未连接/MTU 不足）", "配对失败 -EACCES（IO 能力/密钥分发/绑定信息）",
             "-EALREADY（重复提交连接/扫描请求）", "RADIO EVENTS_CRCERROR 增多（干扰/天线匹配差/频偏）"],
            "nRF 系列 BLE 通过 Zephyr Bluetooth 主机栈工作：先 bt_enable，再配置广播参数/启动广播；GATT 服务用 bt_gatt_service_register 注册，"
            "Notify 需客户端订阅 CCCD 并可根据 MTU 分包；连接参数需满足对端规范并避免过度频繁更新；"
            "2.4 GHz 天线 50 Ω 匹配与净空按 Nordic 参考设计，HSE/HFCLK 与电源去耦按 DK 原理图；nRF53/54 的无线核资源由 NCS 配置，调试用协议栈日志/空口抓包。",
            cmds,
        )
    else:
        ble = B(
            f"{fam_tag} 按外接 BLE 串口 AT 模组口径（若具体型号按 PS 不支持片内 BLE 或需扩展多连接），"
            f"Zephyr UARTE 发送 AT 指令并解析事件，不调用蓝牙主机栈。",
            base_pins,
            nrf_regs[:9],
            ["uart_poll_out()", "uart_poll_in()", "device_is_ready()", "gpio_pin_configure()", "k_sem_take()",
             "AT+BLEINIT", "AT+BLEADVSTART", "AT+BLEADVSTOP", "AT+BLEGATTSNTFY"],
            ["AT 无响应（TX/RX/波特率/共地）", "模组返回 ERROR/BUSY（命令集或上一条未完成）",
             "广播停止后未重开", "UARTE RX 缓冲溢出", "模组供电跌落重启", "连接断开未更新状态机"],
            "外接 BLE AT 模组经 UARTE 与 nRF 主控通信，TX/RX 交叉共地，AT 命令 CRLF 并等待 OK/ERROR；"
            "广播、连接与 GATT 通知由模组完成，主控保存连接状态并处理断线重播；模组供电独立去耦，天线净空按模组规格书。",
            cmds,
        )
    eth = B(
        f"{fam_tag} 无内置以太网 MAC，本表按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，"
        f"CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP。",
        base_pins,
        ["SPIM0 CONFIG/ORC/ENABLE（接 W5500）", "SPIM0 数据寄存器与事务（按 Zephyr SPI API）",
         "GPIO CS/INT/RST 配置与中断（GPIOTE/GPIO 驱动）", "CLOCK HFCLK 与 SPIM 时钟源", "RCC 无（nRF 时钟由 CLOCK 外设管理）",
         "W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR", "W5500 SIPR/RTR/RCR", "W5500 Sn_TX_FSR/Sn_RX_RSR"],
        ["spi_write()", "spi_read()", "spi_transceive()", "spi_release()", "gpio_pin_configure()", "gpio_pin_set()",
         "gpio_pin_interrupt_configure()", "k_sem_take()", "device_is_ready()", "W5500 Sn_CR 写寄存器"],
        ["W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错）", "SPI 模式/位序不匹配导致读写错位", "W5500 复位未完成/PHY Link Down",
         "Socket 打开失败（Sn_CR 未清/端口占用）", "INT 中断未清导致反复触发", "TCP 连接超时（ARP/路由/对端）",
         "GPIO CS/INT 与 nRF 其他外设引脚冲突（按板级 pinout）", "3.3V 去耦不足导致 W5500 异常"],
        "nRF 主控通过 SPIM 外接 W5500 时，SPI 模式 0、先低时钟验证版本寄存器，CS 独立控制且 INT/RST 独立 GPIO；Zephyr 中用设备树配置 spim 节点、"
        "gpio 中断与 k_sem 通知任务，避免在 ISR 中做 SPI 事务；W5500 侧确认 PHY Link 与网络参数后再开 Socket，清 Sn_IR 标志；"
        "3.3V 供电加 100nF+10uF 去耦，SPI 走线短并与射频天线保持距离。",
        cmds,
    )
    if thread_int:
        thread = B(
            f"{fam_tag} 内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 配置），"
            f"Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存配置。",
            base_pins,
            nrf_regs,
            ["otInstanceInitSingle()", "otIp6SetEnabled()", "otThreadSetEnabled()", "otThreadStart()",
             "otJoinerStart()", "otThreadGetLinkMode()", "otUdpOpen()", "otUdpSend()", "otUdpBind()",
             "net_if_up()", "net_mgmt()", "k_sem_take()"],
            ["OT_ERROR_INVALID_STATE（Thread 接口未启用）", "OT_ERROR_NO_BUFS（IPv6/UDP 缓冲不足）",
             "OT_ERROR_CHANNEL_ACCESS_FAILURE（信道忙/干扰）", "OT_ERROR_FAILED（入网/父节点选择失败）",
             "NRF_ERROR_INVALID_STATE（RADIO 被 BLE 占用/未释放）", "NRF_ERROR_NOT_SUPPORTED（型号不支持 802.15.4）",
             "Thread 入网失败（Master Key/PAN ID/Channel/边界路由器不匹配）", "IPv6 前缀未下发（OTBR NAT64/SLAAC 配置）",
             "RADIO EVENTS_CRCERROR 增多（共存干扰/天线失配）", "-ENOMEM（OpenThread 任务/缓冲不足）"],
            "nRF 系列运行 OpenThread 时需在 NCS/Zephyr 中启用 802.15.4 与 OpenThread，配置网络参数（Channel、PAN ID、Master Key）并对接边界路由器；"
            "SED 通过父节点轮询与睡眠降低功耗，广播/组播需节流；BLE 与 802.15.4 共用 2.4 GHz 射频时由 NCS 的 Radio 共存调度分时，"
            "应用不要直接抢占 RADIO 外设；天线 50 Ω 匹配、HSE/HFCLK 与电源去耦按 Nordic 参考设计，抓包核对信道与帧计数器。",
            cmds,
        )
    else:
        thread = B(
            f"{fam_tag} 当前型号/板卡无片内 802.15.4（nRF52832/52810 仅 BLE），Thread/Zigbee 按 UART/SPI 外接 802.15.4 模组或外部边界路由器口径；"
            f"主控用 Zephyr UARTE/SPIM 与 GPIO 解析 AT/自定义帧，不声称片上 Thread 射频。",
            base_pins,
            nrf_regs[:9],
            ["uart_poll_out()", "uart_poll_in()", "spi_write()", "spi_read()", "gpio_pin_configure()",
             "gpio_pin_set()", "k_sem_take()", "AT+JOIN", "AT+STATE", "AT+SEND"],
            ["模组 AT 无响应（TX/RX/波特率/共地）", "入网失败（PAN ID/Channel/Master Key/边界路由器）",
             "AT 返回 ERROR（命令集/参数格式）", "UARTE 溢出（事件行过长/未及时读）", "模组 NVM 未保存导致重启掉网",
             "模组供电跌落（射频峰值电流）", "边界路由器前缀/防火墙阻断 IPv6", "SPI 模组 CS/时钟模式不匹配"],
            "nRF52832/52810 等无 802.15.4 的型号需外接 802.15.4/Thread 模组，UARTE TX/RX 交叉共地并先验证 AT/帧协议；"
            "Thread 入网参数与边界路由器一致，入网后保存网络配置并处理父节点切换；若使用 52840/52833，可直接用 NCS OpenThread，但需在配置中启用 802.15.4 并按共存规则与 BLE 分时。",
            cmds,
        )
    lorawan = B(
        f"{fam_tag} 无片内 Sub-GHz 射频，本表按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；"
        f"射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估。",
        base_pins,
        ["SPIM0 CONFIG/ORC/ENABLE（接 SX1262）", "SPIM0 数据与事务（按 Zephyr SPI API）",
         "GPIOTE/GPIO CS/RESET/BUSY/DIO1", "CLOCK HFCLK 与低功耗时钟", "RTC0/TIMER0 或低功耗时基（接收窗口调度）",
         "SX1262 SetStandby/SetRfFrequency/SetTx/SetRx 命令", "SX1262 SetDioIrqParams/GetIrqStatus/ClearIrqStatus",
         "SX1262 SetPaConfig/SetPacketParams/SetModulationParams"],
        ["spi_write()", "spi_read()", "spi_transceive()", "gpio_pin_configure()", "gpio_pin_set()",
         "gpio_pin_interrupt_configure()", "k_sem_take()", "k_sleep()", "AT+JOIN", "AT+SEND",
         "RADIO_SET_STANDBY", "RADIO_SET_RF_FREQUENCY"],
        ["SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电）", "SX1262 BUSY 常高（复位时序/晶振/供电）",
         "DIO1 中断未触发（IRQ 映射/GPIO 中断未清）", "LoRaWAN Join 失败（频段/AppKey/网关/天线）",
         "发送占空比超限或 RX1/RX2 错过（定时器误差）", "发射瞬时欠压复位（3.3V 峰值电流不足）",
         "天线驻波/净空差导致距离短", "UARTE AT 模组响应解析错（CRLF/超时/缓冲）"],
        "nRF 主控外接 SX1262 时 SPIM 模式 0、先低时钟验证状态，RESET/BUSY/DIO1 用 GPIO/中断并按数据手册时序；低功耗时用 RTC/TIMER 调度 RX1/RX2 窗口，"
        "发射前确认 3.3V 供电与去耦余量；LoRaWAN 按地区频段与占空比运行，OTAA 入网保存会话，Class A 遵循上行后开窗；"
        "若用 AT 模组则通过 UARTE 发 AT+JOIN/AT+SEND 并按行解析事件，天线 50 Ω 匹配与净空按模组规格书。",
        cmds,
    )
    if thread_int:
        mqtt = B(
            f"{fam_tag} 在 Zephyr + OpenThread/Thread 网络接口上运行 MQTT 客户端（Zephyr mqtt_client API），"
            f"经边界路由器访问 broker；BLE 侧可做网关桥接。MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理。",
            base_pins,
            nrf_regs[:9] + ["Thread IPv6 netif 与 MQTT 客户端缓冲（内存/SRAM 预算）", "RADIO 共存调度（BLE/802.15.4 按 NCS 配置）"],
            ["net_if_up()", "net_mgmt()", "mqtt_client_init()", "mqtt_connect()", "mqtt_publish()",
             "mqtt_subscribe()", "mqtt_input()", "mqtt_live()", "mqtt_disconnect()", "mqtt_abort()",
             "zsock_poll()", "k_sleep()"],
            ["MQTT 连接超时 -ETIMEDOUT（边界路由器/前缀/防火墙）", "MQTT CONNACK 0x05（认证/ACL 拒绝）",
             "MQTT CONNACK 0x02（Client ID 非法）", "-ENOMEM（Zephyr MQTT/网络缓冲不足）",
             "Keep Alive 超时（主循环阻塞/未调用 mqtt_input/mqtt_live）", "订阅回调未处理（未调用 mqtt_input 或回调阻塞）",
             "Thread 网络未 UP 导致连接失败（net_if_up/入网未完成）", "QoS1 重复发布（PUBACK 丢失未处理）",
             "-ECONNREFUSED（broker 端口未监听/拒绝）"],
            "nRF 上 Zephyr MQTT 运行在 Thread IPv6 或外接网络接口之上，使用前确保 OpenThread 已入网且边界路由器下发前缀；"
            "初始化 mqtt_client_init → mqtt_connect，周期驱动 mqtt_input/mqtt_live，发布/订阅处理 QoS 与 CONNACK；"
            "Client ID 全局唯一，Keep Alive 与重连退避避免 broker 踢线；BLE/802.15.4 共存按 NCS 配置分时，内存紧张时限制主题长度与并发会话；"
            "若无 Thread 边界路由器，可使用外接 ESP-AT 网关的 AT+MQTT* 指令作为替代方案。",
            cmds,
        )
        tls = B(
            f"{fam_tag} 在 Zephyr + OpenThread/Thread 上使用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，"
            f"证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 配置。",
            base_pins,
            nrf_regs[:9] + ["mbedTLS SSL 配置/证书/熵源缓冲（SRAM 预算）", "Zephyr TLS 凭据存储（tls_credential_add）"],
            ["tls_credential_add()", "mbedtls_ssl_init()", "mbedtls_ssl_config_init()", "mbedtls_ssl_config_defaults()",
             "mbedtls_x509_crt_parse()", "mbedtls_ssl_setup()", "mbedtls_ssl_set_hostname()", "mbedtls_ssl_set_bio()",
             "mbedtls_ssl_handshake()", "mbedtls_ssl_write()", "mbedtls_ssl_read()", "psa_crypto_init()"],
            ["mbedtls_ssl_handshake 返回 -0x2700（CA/主机名/时间校验失败）", "mbedtls_x509_crt_parse 返回 -0x2180（证书格式错）",
             "证书过期或未设置系统时间（Zephyr 时间同步）", "主机名/SAN 不匹配（set_hostname 缺失）",
             "-ENOMEM（mbedTLS 缓冲/证书链占用 SRAM 过多）", "熵源未就绪（RNG/TRNG 初始化失败）",
             "tls_credential_add 返回 -EEXIST/-ENOMEM（凭据类型/槽位/长度问题）", "TLS 版本/套件与 broker 不兼容（1.2/1.3）",
             "Thread 网络未 UP 导致握手超时（边界路由器/前缀）", "PSA Crypto 未初始化导致加密操作失败"],
            "nRF 上 Zephyr mbedTLS 使用 tls_credential_add 安装 CA/客户端证书/私钥，配置 hostname/SNI 与 bio 后握手；失败用 mbedtls_strerror 定位，"
            "常见 -0x2700 为 CA/时间/主机名；生产禁止关闭证书校验，双向 mTLS 保护私钥并优先用安全存储/PSA；"
            "TLS 占用 SRAM 较大，按 NCS 配置裁剪缓冲和并发会话，Thread 网络需先 net_if_up 并确认边界路由器可达；若资源不足可用外接 AT 模组终止 TLS。",
            cmds,
        )
        network = B(
            f"{fam_tag} 在 Zephyr 上使用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，"
            f"BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 配置。",
            base_pins,
            nrf_regs[:9] + ["Thread IPv6 netif/路由与 Zephyr socket 缓冲", "net_mgmt 事件与低功耗时基（RTC/TIMER 或对应系列低功耗计数器）"],
            ["net_if_up()", "net_mgmt()", "zsock_socket()", "zsock_connect()", "zsock_bind()", "zsock_listen()",
             "zsock_accept()", "zsock_send()", "zsock_recv()", "zsock_poll()", "zsock_close()",
             "otUdpOpen()", "otUdpSend()", "k_sleep()"],
            ["zsock_socket 返回 -ENOMEM/-EMFILE（socket/文件描述符不足）", "zsock_connect 返回 -ETIMEDOUT（路由/边界路由器/防火墙）",
             "zsock_connect 返回 -ECONNREFUSED（对端未监听）", "zsock_send 返回 -ENOBUFS/-EAGAIN（网络缓冲/非阻塞）",
             "zsock_recv 返回 0（对端关闭）或 -ECONNRESET（RST）", "Thread 网络未 UP（net_if_up/入网/前缀未完成）",
             "zsock_poll 返回 0（超时/未设事件）", "IPv6 地址不可达（边界路由器 NAT64/SLAAC 问题）",
             "低功耗下丢包（未按 NCS 配置休眠与轮询）", "DNS 解析失败 -EAI_AGAIN（未配置 DNS/代理）"],
            "nRF 的 Zephyr socket/zsock 经 Thread IPv6 通信，使用前确认 OpenThread 入网、net_if_up 与边界路由器前缀/路由；"
            "UDP/CoAP 适合低功耗小包，TCP 长连接需 Keepalive/应用心跳并处理 -ETIMEDOUT/-ECONNRESET；socket 资源有限，按 NCS 配置文件描述符与缓冲；"
            "低功耗 SED 通过轮询父节点唤醒，广播/组播节流；调试按 net_if → IPv6 地址/路由 → UDP/TCP → 应用顺序排查，BLE 可作配网/诊断旁路。",
            cmds,
        )
    else:
        mqtt = B(
            f"{fam_tag} 无内置 Thread 网络接口的型号/板卡，MQTT/HTTP 经 UARTE 外接 ESP-AT 网关执行 AT+MQTT* 指令，"
            f"主控不运行 IP 协议栈；若使用 nRF52840/52833 的 802.15.4，可按 NCS OpenThread + Zephyr MQTT 原生方案实现。",
            base_pins,
            nrf_regs[:9] + ["ESP-AT 模组 MQTT 会话与 UARTE 事件解析缓冲"],
            ["uart_poll_out()", "uart_poll_in()", "device_is_ready()", "gpio_pin_configure()", "k_sem_take()",
             "AT+MQTTUSERCFG=0,1,\"client\",\"user\",\"pass\",0,0,\"\"", "AT+MQTTCONN=0,\"broker\",1883,0",
             "AT+MQTTPUB=0,\"topic\",\"payload\",1,0", "AT+MQTTSUB=0,\"topic\",1"],
            ["AT+MQTTCONN 返回 ERROR（broker/端口/认证）", "MQTT CONNACK 0x05（认证/ACL）",
             "MQTT CONNACK 0x02（Client ID 被拒绝）", "Keep Alive 超时（未发 PING/主循环阻塞）",
             "AT+MQTTPUB ERROR（未连接/负载超限）", "UARTE 行缓冲溢出或丢事件",
             "模组供电跌落重启导致掉线", "订阅事件未解析导致业务超时"],
            "nRF52832/52810 等无 802.15.4 的型号外接 ESP-AT 网关时，先验证 UARTE AT 通道再配置 MQTT Client ID/账号/Keep Alive；"
            "发布/订阅按行解析 OK 与事件，使用环形缓冲与超时避免阻塞；断线指数退避重连，QoS1 处理 PUBACK/重发；"
            "MQTT over TLS 走 8883 并配置模组 SSL 证书/时间；若使用 nRF52840/52833 可直接 NCS OpenThread + Zephyr MQTT，但需正确配置 802.15.4 与边界路由器。",
            cmds,
        )
        tls = B(
            f"{fam_tag} 无 Thread 网络接口时由外接 ESP-AT 模组终止 TLS（AT+CIPSTART=\"SSL\"），主控负责时间同步、证书槽位配置与重试；"
            f"nRF52840/52833 若使用 OpenThread + Zephyr mbedTLS，则按 NCS 的 tls_credential_add/mbedTLS 方案配置。",
            base_pins,
            nrf_regs[:9] + ["ESP-AT 模组 SSL 上下文/证书槽位（按 AT 命令集）"],
            ["uart_poll_out()", "uart_poll_in()", "gpio_pin_configure()", "k_sem_take()",
             "AT+CIPSTART=\"SSL\",\"host\",443", "AT+CIPSSLCONF?", "AT+CIPSSLCONF=0", "AT+CIPSEND", "AT+CIPCLOSE"],
            ["AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存）", "TLS 握手失败（CA/时间/主机名）",
             "证书过期或未设置 SNI", "模组证书槽位不足（旧证书未释放）", "时间未同步导致证书校验失败",
             "TLS 会话内存不足导致模组重启", "TLS alert handshake_failure（套件不兼容）", "未等待握手完成就发送数据"],
            "外接 AT 模组 TLS 需先同步时间并配置 CA/主机名/SNI，AT+CIPSTART=\"SSL\" 连 443/8883，失败先查证书有效期/CA 链/主机名；"
            "若在 nRF52840/52833 上用 NCS OpenThread + mbedTLS，则用 tls_credential_add 安装凭据并配置 SSL 上下文，控制 SRAM 占用；"
            "无论哪种方案都不得关闭证书校验，双向 mTLS 保护私钥，调试可抓包/协议栈日志定位握手阶段。",
            cmds,
        )
        network = B(
            f"{fam_tag} 无内置 Thread 网络接口时经 UARTE 外接 ESP-AT 网关承载 TCP/UDP/HTTP，主控实现 AT 命令队列、+IPD 解析、超时重连；"
            f"或使用 nRF52840/52833 的 OpenThread + Zephyr socket 原生路径（按 NCS 配置）。",
            base_pins,
            nrf_regs[:9] + ["ESP-AT +IPD/多连接状态（AT 模组）", "Zephyr socket/Thread netif（原生路径备选）"],
            ["uart_poll_out()", "uart_poll_in()", "device_is_ready()", "gpio_pin_configure()", "k_sem_take()",
             "AT+CIPMUX=1", "AT+CIPSTART=0,\"TCP\",\"host\",port", "AT+CIPSEND=0,len", "AT+CIPCLOSE=0", "AT+CIFSR"],
            ["AT+CIPSTART ERROR（连接数满/端口错/网络未就绪）", "AT+CIPSEND ERROR（长度超限/未连接）",
             "+IPD 长度解析错导致数据错位", "多连接 ID 混用（CIPMUX/连接号不对应）",
             "AT 应答超时（模组忙/主循环阻塞）", "心跳超时未重连（NAT 老化）",
             "UARTE 缓冲溢出（未用中断/异步接收）", "原生路径 net_if_up 失败/Thread 未入网（NCS 配置）"],
            "无 802.15.4 的 nRF 型号网络方案用 UARTE AT 网关：实现行缓冲、命令队列、+IPD 十六进制长度解析与连接 ID 管理，TCP 长连接加 Keepalive/心跳；"
            "断线按指数退避重连，错误先看 AT 文本再查无线信号/供电；若采用 nRF52840/52833 的 OpenThread 原生路径，先确保 net_if_up 与边界路由器前缀，"
            "再使用 zsock socket/poll 并处理 -ETIMEDOUT/-ECONNRESET；两种路径均需注意 2.4 GHz 天线净空与低功耗调度。",
            cmds,
        )
    return {"wifi": wifi, "ble": ble, "ethernet": eth, "thread": thread, "lorawan": lorawan,
            "mqtt": mqtt, "tls": tls, "network": network}


# ===================================================================== 5. AVR / ATmega
_AVR_UART = {
    "atmega328p": ["UDR0", "UCSR0A", "UCSR0B", "UCSR0C", "UBRR0L", "UBRR0H", "USART_RX_vect", "USART_UDRE_vect"],
    "atmega2560": ["UDR0", "UCSR0A", "UCSR0B", "UCSR0C", "UBRR0L", "UBRR0H", "UDR1", "UCSR1A", "UCSR1B", "UCSR1C",
                    "UBRR1L", "UCSR2A", "UCSR3A", "USART0_RX_vect"],
    "atmega32u4": ["UDR1", "UCSR1A", "UCSR1B", "UCSR1C", "UBRR1L", "UBRR1H", "USART1_RX_vect", "USART1_UDRE_vect"],
    "avr-other": ["UDR0", "UCSR0A", "UCSR0B", "UCSR0C", "UBRR0L", "UBRR0H", "USART0_RX_vect", "USART0_UDRE_vect"],
    "avr-toolchain": ["UCSR0A", "UCSR0B", "UCSR0C", "UDR0", "UBRR0L", "UBRR0H"],
}


def _avr_build(key, variant, meta, d):
    label = meta["label"]
    sdk = meta["sdk"]
    sdk0 = sdk.split(" / ")[0]
    docv = meta["docver"].split(" / ")[0]
    fam_tag = f"{label}（{variant}）" if variant else label
    is_tiny = key == "attiny"
    is_tool = key == "avr-toolchain"
    if is_tiny:
        supp = ("ATtiny 系列按具体子型号区分：经典 tinyAVR（如 ATtiny25/45/85）通常无独立硬件 UART/SPI，需软件串行/USI 扩展；"
                "tinyAVR 0/1/2 子型号带硬件 USART/SPI/TWI，按对应 DS 与寄存器命名使用。全部无线/网络能力均按外接模组口径，不写成片内射频。")
    elif key == "atmega2560":
        supp = "ATmega2560 有 4 个硬件 USART 与 1 个 SPI，适合多串口接 Wi-Fi/BLE/LoRa 模组；无片内无线/以太网/无线协议栈，全部经 UART/SPI 外接模组。"
    elif key == "atmega32u4":
        supp = "ATmega32U4 有 1 个硬件 USART、SPI 与片内 USB 控制器（USB CDC/DFU 可用），无片内无线/以太网；网络能力经 UART/SPI 外接模组。"
    elif key == "avr-toolchain":
        supp = "AVR 工具链/熔丝/ISP 子类聚焦编译、烧录、熔丝、串口监控与 AT 模组联调；目标芯片的无线/网络能力均经 UART/SPI 外接模组实现。"
    elif key == "avr-other":
        supp = "其他 AVR（经典 megaAVR 与 megaAVR 0-series 等）按具体型号核对 UART/SPI/TWI 数量与寄存器命名；无片内无线/以太网，网络经外接模组。"
    else:
        supp = "ATmega328P 有 1 个硬件 USART、SPI 与 TWI，无片内无线/以太网；Wi-Fi/BLE/Thread/LoRaWAN 均经 UART/SPI 外接 3.3V 模组并做 5V↔3.3V 电平转换。"
    own_pins = [p for p in meta.get("pins", []) if re.search(r"PD[0-7]|PB[0-7]|PC[0-6]|PE[0-7]|PF[0-7]|PG[0-7]|PH[0-7]|PJ[0-7]|P[0-7]|RESET|XTAL|AREF|AVCC|VCC|GND|USB", p)]
    base_pins = dedup(own_pins[:5] + [
        "UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地）",
        "SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换）",
        "I2C SDA/SCL（4.7k 上拉，外接状态屏/传感器，按目标板电平）",
        "模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入）",
        "5V→3.3V LDO 或电平转换板（模组独立供电共地，留 500 mA 峰值余量）",
        "ANT 天线净空与 50 Ω 匹配（模组板载天线/IPEX，远离金属与电源）",
        "ISP 下载口 MOSI/MISO/SCK/RESET（6-pin/10-pin，按板卡原理图）",
        "晶振/复位/电源去耦（100nF 靠近 VCC，复位 10k 上拉，按板卡原理图）",
        "USB-TTL 调试串口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动）",
    ], 16)
    if key == "atmega32u4":
        base_pins = dedup(base_pins + ["USB D-/D+（片内 USB 控制器，按板卡与保险丝/晶振设计）"], 17)
    elif key == "avr-toolchain":
        base_pins = dedup(base_pins + ["目标板 6-pin/10-pin ISP 排针与 USBasp/Atmel-ICE 接线（VTG/MOSI/MISO/SCK/RESET/GND）"], 17)
    elif key == "attiny":
        base_pins = dedup(base_pins + ["ATtiny 低引脚数封装（8-pin 等）复用受限：UART/SPI/I2C 需软件模拟或 USI 扩展，按具体型号 DS 核对"], 17)
    if is_tiny:
        regs_core = ["USICR", "USISR", "USIDR", "DDRB", "PORTB", "PINB", "GIMSK", "PCMSK", "MCUCR",
                     "TCCR0A", "TCCR0B", "TCNT0", "OCR0A", "WDTCSR"]
        apis_core = ["DDRB |= (1 << PB2)", "PORTB &= ~(1 << PB2)", "PORTB |= (1 << PB2)", "_delay_us()",
                     "USICR 配置 USI 时钟/模式", "USISR 清计数/标志", "USIDR 移位收发", "GIMSK |= (1 << PCIE)", "PCMSK |= (1 << PCINT0)"]
        uart_desc = "经典 ATtiny 无独立硬件 UART（使用软件串行或 USI）；部分 tinyAVR 0/1/2 子型号有硬件 USART0/SPI0/TWI0，按具体型号 DS 切换寄存器。"
    elif is_tool:
        regs_core = ["目标芯片 UART/SPI/TWI 寄存器（按具体 AVR 型号 DS）", "UCSR0A/UCSR0B/UCSR0C/UDR0/UBRR0L/UBRR0H（经典 megaAVR 命名）",
                     "SPCR/SPSR/SPDR（SPI 控制/状态/数据）", "TWBR/TWCR/TWDR/TWSR（TWI 控制/状态/数据）",
                     "MCUSR/MCUCR（复位原因/掉电检测/启动）", "CLKPR（时钟预分频，按型号）", "WDTCSR（看门狗）",
                     "SPMCSR/EEPROM 控制（按型号与引导区）", "FUSE/LOCK 位（熔丝/加密位，按具体型号与编程器）"]
        apis_core = ["avr-gcc -mmcu=目标型号 -Os main.c -o firmware.elf", "avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex",
                     "avrdude -c usbasp -p 目标型号 -U flash:w:firmware.hex:i", "avr-size -C --mcu=目标型号 firmware.elf",
                     "avr-objdump -h firmware.elf", "avr-gcc -E -dM -mmcu=目标型号 - < /dev/null", "熔丝写入前 avrdude -U hfuse:r:-:h 备份",
                     "UCSR0B |= (1 << RXEN0) | (1 << TXEN0)", "ISR(USART0_RX_vect) 接收中断"]
        uart_desc = "AVR 工具链子类以 avr-gcc/avr-libc/avrdude 命令为主线，寄存器名按目标型号选择经典 megaAVR 或 megaAVR 0-series 命名。"
    else:
        u = _AVR_UART[key]
        regs_core = u + ["SPCR", "SPSR", "SPDR", "TWBR", "TWCR", "TWDR", "TWSR", "EICRA", "EIMSK",
                         "SMCR", "MCUCR", "PRR", "WDTCSR"]
        if key == "atmega32u4":
            regs_core = dedup(u + ["SPCR", "SPSR", "SPDR", "TWBR", "TWCR", "TWDR", "TWSR", "EICRA", "EIMSK",
                                   "MCUCR", "SMCR", "PRR1", "UDCON", "UHWCON", "USBSTA"])
            apis_core = ["UCSR1B |= (1 << RXEN1) | (1 << TXEN1)", "UCSR1B |= (1 << RXCIE1)", "UBRR1L = 8",
                         "while (!(UCSR1A & (1 << UDRE1)))", "UDR1 = c", "ISR(USART1_RX_vect)", "SPCR |= (1 << SPE) | (1 << MSTR)",
                         "SPDR = byte; while (!(SPSR & (1 << SPIF)))", "TWCR = (1 << TWINT) | (1 << TWEN)"]
        else:
            ureg = 0 if key != "atmega32u4" else 1
            apis_core = [f"UCSR{ureg}B |= (1 << RXEN{ureg}) | (1 << TXEN{ureg})", f"UCSR{ureg}B |= (1 << RXCIE{ureg})",
                         f"UBRR{ureg}L = 8", f"while (!(UCSR{ureg}A & (1 << UDRE{ureg})))", f"UDR{ureg} = c",
                         "ISR(USART_RX_vect)" if key == "atmega328p" else "ISR(USART0_RX_vect)",
                         "SPCR |= (1 << SPE) | (1 << MSTR)", "SPDR = byte; while (!(SPSR & (1 << SPIF)))",
                         "TWCR = (1 << TWINT) | (1 << TWEN)"]
        uart_desc = f"{label} 串口使用 {u[1]} 等寄存器，逐字节中断/DMA?（AVR 无 DMA，使用中断或轮询）；5V TTL 接 3.3V 模组需电平转换。"
    cmds = meta_cmds(meta, ["picocom -b 115200 /dev/ttyUSB0"], 12)

    def mk(inst, errs, note, regs=None, apis=None):
        return B(inst, base_pins, regs or regs_core, apis or apis_core, errs, note, cmds)

    wifi = mk(
        f"{fam_tag} 无片内 Wi-Fi，本表经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 {sdk0} avr-libc 寄存器驱动实现环形接收缓冲与 AT 状态机；"
        f"{supp}",
        ["AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）", "AT 无响应（TX/RX 未交叉/波特率/未共地/电平错）",
         "串口接收溢出 UDR 未及时读（中断阻塞/无环形缓冲）", "AVR RAM 不足（2 KB 级 SRAM 同时存 AT 行与 +IPD 缓冲）",
         "5V TTL 与 3.3V 模组直连导致通信异常或损坏引脚", "模组 3.3V 供电不足导致复位（未加 LDO/去耦）",
         "UART 波特率误差大（晶振选型/UBRR 计算错）", "AT ERROR（固件命令集不匹配/未以 CRLF 结尾）"],
        "8-bit AVR 接 ESP-AT 模组时禁用 5V 直连 3.3V 引脚，使用电平转换/分压并共地；UART 用接收中断 + 环形缓冲，行解析在超时内完成，主循环只跑状态机；"
        "SRAM 很小，AT 命令行与响应行限制长度，+IPD 数据边收边处理，避免整包拷贝；模组 3.3V 独立 LDO + 100nF/10uF，天线净空与 50 Ω 匹配按模组规格书；"
        "波特率与 UBRR 按目标晶振和工作模式重算，115200 8N1 只是起点。",
    )
    ble = mk(
        f"{fam_tag} 无片内 BLE，本表经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），{sdk0} 侧只实现串口行解析、状态机与重试；"
        f"若使用 tinyAVR 无硬件 UART 的子型号，需软件串行并降低波特率/校验时序。",
        ["BLE 模组 AT 无响应（TX/RX 反接/波特率/电平/共地）", "AT 返回 ERROR（命令集/广播数据格式错）",
         "广播数据超 31 字节（AD Structure 长度限制）", "广播停止后未重开（连接结束状态未处理）",
         "UART 接收中断丢字节（ISR 执行时间长/未清标志）", "模组供电跌落导致重启（3.3V 峰值电流）",
         "5V 模组直连 3.3V 主控或 3.3V 模组直连 5V 引脚（电平错）", "STATE/INT 引脚未去抖导致状态机误触发"],
        "AVR 外接 BLE AT 模组时 UART TX/RX 交叉并共地，5V 系统必须做电平转换；AT 命令 CRLF 结尾，响应按行解析并等待 OK/ERROR，"
        "广播、连接与通知由模组协议栈完成，主控只维护连接状态并在断线后重播；广播数据按 AD Structure 组织且不超过 31 字节；"
        "模组 3.3V 独立供电并靠近去耦电容，天线净空按模组规格书；无硬件 UART 的 tiny 型号用软件串行需保证时序并降低速率。",
    )
    eth = mk(
        f"{fam_tag} 无内置以太网 MAC，本表经 SPI 外接 W5500 以太网控制器，主控使用 {sdk0} avr-libc 的 SPCR/SPSR/SPDR 寄存器驱动，"
        f"通过 GPIO 控制 CS/INT/RST 并访问 W5500 Socket 寄存器；AVR 与 W5500 之间必须做 5V↔3.3V 电平转换。",
        ["W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/电平/供电错）", "SPI 模式/时钟相位错导致读写数据错位",
         "W5500 复位未完成或 PHY Link Down（网线/变压器）", "Socket 打开失败（Sn_CR 未清/端口被占用）",
         "Sn_IR 中断未清导致反复触发", "TCP 连接超时（ARP 失败/对端未监听/路由错）",
         "AVR SRAM 不足（Socket 缓冲/AT 行/响应拼接超出 2 KB 级内存）", "5V AVR GPIO 直连 3.3V W5500 损坏引脚（未电平转换）"],
        "AVR 接 W5500 时 SPI 模式 0、先低时钟读版本寄存器确认通信，CS 独立 GPIO 并在事务全程拉低；5V AVR 的 SCK/MOSI/CS 必须经电平转换到 3.3V，MISO 由 W5500 输出可直接经分压/电平转换读取；"
        "W5500 RST 复位后等 PHY Link，网络参数写 SIPR/子网/网关与 Socket 端口/模式；AVR RAM 紧张，收包按小缓冲分块处理并关闭未用 Socket；"
        "INT 接 INT0/INT1/PCINT 并清 Sn_IR，调试先查 SPI 回读与链路状态。",
    )
    thread = mk(
        f"{fam_tag} 无内置 802.15.4，本表经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 {sdk0} 寄存器 UART 驱动实现命令/事件解析；"
        f"Thread 入网参数由边界路由器约定，不声称片内 IEEE 802.15.4 能力。",
        ["模组 AT 无响应（TX/RX/波特率/电平/共地）", "入网失败（PAN ID/Channel/Master Key 不匹配）",
         "AT 返回 ERROR（命令集/参数格式错）", "UART 接收缓冲溢出（事件行过长或中断阻塞）",
         "模组 NVM 未保存导致重启掉网", "模组供电跌落（射频峰值电流）",
         "边界路由器前缀/防火墙阻断 IPv6", "5V 与 3.3V 电平不匹配导致串口乱码"],
        "AVR 外接 802.15.4/Thread 模组时，UART 交叉共地并做 5V↔3.3V 电平转换，先验证 AT/串口帧格式；Thread 入网需统一 Channel、PAN ID、Master Key 并对接边界路由器，"
        "入网成功后保存参数、断线按退避重试；模组 3.3V 独立 LDO 去耦，天线净空按模组规格书；事件行解析注意 AVR 小 RAM 并避免在中断中长时间处理。",
    )
    lorawan = mk(
        f"{fam_tag} 无内置 Sub-GHz，本表经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 {sdk0} 寄存器驱动实现 SPI/GPIO 时序与重试；"
        f"射频与 LoRaWAN 协议栈由模组完成，OTAA/占空比/接收窗口由主控状态机或模组固件管理。",
        ["SPI 读 SX1262 版本/状态为 0x00/0xFF（MISO/CS/电平/供电）", "SX1262 BUSY 常高（复位时序/晶振/供电）",
         "DIO1 中断未触发（IRQ 映射/EXTI 引脚/未清 IRQ）", "LoRaWAN Join 失败（频段/AppKey/网关/天线）",
         "发送占空比超限或 RX1/RX2 错过（定时器误差）", "发射瞬时欠压复位（3.3V 峰值电流/去耦不足）",
         "AT 模组响应解析错（CRLF/超时/缓冲）", "5V AVR 与 3.3V LoRa 模组未电平转换"],
        "AVR 接 SX1262 时 SPI 模式 0、先低时钟验证状态，CS/RESET/BUSY/DIO1 独立 GPIO 且 5V 侧做电平转换；RESET 时序与 BUSY 等待按数据手册，"
        "DIO1 接 INT0/INT1/PCINT 并清 IRQ；LoRaWAN 按地区频段与占空比调度，OTAA 入网后保存会话，Class A 上行后开 RX1/RX2；"
        "若用 AT 模组则 UART 命令 CRLF 行解析并处理超时；模组 3.3V 独立供电去耦，天线 50 Ω 匹配与净空按规格书。",
    )
    mqtt = mk(
        f"{fam_tag} 无片内 TCP/IP 与 MQTT 协议栈，本表经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，"
        f"主控用 {sdk0} 小缓冲行状态机解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP 或 mbedTLS。",
        ["AT+MQTTCONN 返回 ERROR（broker/端口/认证/网络未就绪）", "MQTT CONNACK 0x05（用户名密码/ACL 拒绝）",
         "MQTT CONNACK 0x02（Client ID 被拒绝）", "Keep Alive 超时断线（未发 PING 或任务阻塞）",
         "AT+MQTTPUB ERROR（未连接/负载超长）", "UART 行缓冲溢出（响应/订阅事件超 AVR RAM）",
         "模组供电跌落重启导致掉线", "AT 命令未以 CRLF 结尾或未等待 OK"],
        "AVR 经 ESP-AT 网关运行 MQTT 时，先以 115200 8N1 验证 AT OK，再配置 Client ID/账号/Keep Alive 并连接；发布/订阅等待 OK 与事件行，"
        "用固定长度环形缓冲（建议 ≤128–256 B）与超时避免阻塞，长 payload 分片或改用短主题；断线指数退避重连，QoS1 处理 PUBACK/重发；"
        "MQTT over TLS 走 8883 并配置模组 SSL 证书/时间；模组 3.3V 独立供电去耦，天线净空按规格书。",
    )
    tls = mk(
        f"{fam_tag} 不在 8-bit AVR 上原生运行 mbedTLS/TLS 栈（RAM/Flash 预算不适合多证书链握手），本表由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART=\"SSL\" 或 MQTT SSL），"
        f"主控只负责时间同步、证书槽位配置、主机名校验参数与握手失败重试。",
        ["AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存）", "TLS 握手失败（CA 链/主机名/设备时间不同步）",
         "证书过期或未设置 SNI", "模组证书槽位不足（旧证书未释放）", "时间未同步导致证书校验失败",
         "TLS 会话内存不足导致模组重启", "TLS alert handshake_failure（套件不兼容）", "未等建连完成就发送数据"],
        "AVR 资源有限，TLS 应由外接 AT 模组/网关终止，主控先同步时间并配置 CA/主机名/SNI，使用 AT+CIPSTART=\"SSL\" 连接 443/8883；"
        "握手失败先查证书有效期、CA 链、主机名与端口，禁止关闭证书校验绕过；TLS 会话占用模组内存，限制并发并释放旧证书；"
        "UART 行解析使用小缓冲与超时，模组独立 3.3V 供电去耦，天线净空按规格书。",
    )
    network = mk(
        f"{fam_tag} 无片内 LwIP/IP 协议栈，本表经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），"
        f"主控用 {sdk0} 寄存器 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可在 SPI W5500 上实现 Modbus TCP/小 Socket 服务，但需评估 RAM。",
        ["AT+CIPSTART ERROR（连接数满/端口错/网络未就绪）", "AT+CIPSEND ERROR（长度超限/未连接）",
         "+IPD 长度解析错导致数据错位", "多连接 ID 混用（CIPMUX/连接号不对应）",
         "AT 应答超时（模组忙/串口中断阻塞）", "心跳超时未重连（NAT 老化）",
         "UART 环形缓冲溢出（AVR RAM 太小/处理过慢）", "模组供电跌落或电平不匹配导致串口异常"],
        "AVR 的 TCP/UDP 网络通过外接 AT 网关实现：UART 接收中断写入环形缓冲，主循环按 CRLF 解析响应、按十六进制解析 +IPD 长度并绑定连接 ID；"
        "命令队列一次只发一条并等待 OK/ERROR，超时重试，长连接加 Keepalive/应用心跳；RAM 小则限制并发连接与 payload，必要时改用 W5500 分担协议栈；"
        "5V AVR 与 3.3V 模组必须电平转换并共地，模组 3.3V 独立 LDO 去耦，天线净空按规格书。",
    )
    return {"wifi": wifi, "ble": ble, "ethernet": eth, "thread": thread, "lorawan": lorawan,
            "mqtt": mqtt, "tls": tls, "network": network}


# ===================================================================== 6. 8051
def _mcs_build(key, variant, meta, d):
    label = meta["label"]
    sdk = meta["sdk"]
    sdk0 = sdk.split(" / ")[0]
    docv = meta["docver"].split(" / ")[0]
    fam_tag = f"{label}（{variant}）" if variant else label
    is_classic = key == "classic51"
    is_89 = key == "stc89"
    is_15 = key == "stc15"
    is_8 = key == "stc8"
    is_tool = key == "mcs51-toolchain"
    spi_hw = is_15 or is_8
    uart_count = 1 if (is_classic or is_89) else (2 if is_15 else 4)
    if is_tool:
        supp = "8051 工具链与下载子类覆盖 SDCC/Keil C51 编译、packihx/makebin、stcgal/STC-ISP 串口下载与串口监控；目标芯片无线/网络能力均经 UART/SPI 外接模组实现。"
    elif is_classic:
        supp = "经典 8051 为 12T 内核、1 个 UART、无内置 SPI/I2C/ADC，GPIO 为准双向口且 P0 开漏需上拉；无线/网络均经 UART/GPIO 软件 SPI 外接 3.3V 模组，不使用不存在的硬件 SPI 或片内射频。"
    elif is_89:
        supp = "STC89 为增强型 12T/6T 8051、1 个 UART、通常无硬件 SPI，GPIO 准双向且 P0 开漏；无线/网络均经 UART 或 GPIO 软件 SPI 外接 3.3V 模组，禁止把其他增强型 8051 的扩展 SFR 套到本型号。"
    elif is_15:
        supp = "STC15 为 1T 增强型 8051，带硬件 SPI（SPCTL/SPSTAT/SPDAT）与增强 UART/PCA，GPIO 可配推挽/开漏/高阻；无线/网络经 UART/SPI 外接 3.3V 模组，具体外设实例按对应 DS 与 P_SW 切脚。"
    else:
        supp = "STC8 为 1T 增强型 8051，带硬件 SPI、I2C 与多 UART（S2/S3/S4CON，按具体型号）、GPIO 推挽/开漏可配；无线/网络经 UART/SPI 外接 3.3V 模组，扩展 SFR 访问前置 P_SW2.EAXFR。"
    own_pins = [p for p in meta.get("pins", []) if re.search(r"P[0-7]\.|P3\.0|P3\.1|USB|串口|RST|VCC|GND|晶振|电源", p)]
    base_pins = dedup(own_pins[:5] + [
        "UART TXD/RXD（P3.1/P3.0，接 3.3V 模组必须 5V↔3.3V 电平转换/分压，TX/RX 交叉共地）",
        "SPI SCK/MOSI/MISO/CS（硬件 SPI 或 GPIO 软件 SPI，按具体型号与 P_SW 切脚；CS 独立 GPIO）" if spi_hw else "SPI SCK/MOSI/MISO/CS（本型号无硬件 SPI，使用 GPIO 软件 SPI，按具体引脚分配并控制时序）",
        "I2C SDA/SCL（开漏/准双向 + 4.7k 上拉，软件 I2C 或增强型硬件 I2C）",
        "模块 EN/RST/STATE（GPIO 推挽/准双向输出与 INT0/INT1/Px 中断输入）",
        "3.3V LDO 与 5V↔3.3V 电平转换（模组独立供电共地，留 500 mA 峰值余量）",
        "ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电源）",
        "ISP/下载口（按具体型号与编程器接线；与 UART 模组共用 P3.0/P3.1 时先断开模组）",
        "时钟/复位/电源去耦（晶振或内部 IRC 按具体型号，100nF 靠近 VCC，复位 10k 上拉 + 按钮）",
        "USB-TTL 调试口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动）",
    ], 17)
    if is_tool:
        base_pins = dedup(base_pins + ["USB-TTL TX→目标 P3.0(RXD)、RX→目标 P3.1(TXD)、GND↔目标 GND（STC-ISP/stcgal 冷启动下载）",
                                       "目标板电源开关/VCC 与冷启动操作点（先点下载再上电，按具体型号）"], 19)
    if is_classic:
        regs_core = ["SCON", "SBUF", "TMOD", "TCON", "TH1", "TL1", "PCON", "IE", "IP", "P0", "P1", "P2", "P3", "PSW", "ACC", "SP"]
        apis_core = ["SCON = 0x50", "TMOD = (TMOD & 0x0F) | 0x20", "TH1 = 0xFD", "TL1 = 0xFD", "TR1 = 1",
                     "ES = 1; EA = 1", "SBUF = c; while (!TI); TI = 0", "void uart_isr(void) interrupt 4",
                     "IT0 = 1; EX0 = 1", "sbit SCK = P1^5; sbit MOSI = P1^6; sbit MISO = P1^7; sbit CS = P1^1"]
    elif is_89:
        regs_core = ["SCON", "SBUF", "TMOD", "TCON", "TH1", "TL1", "AUXR", "T2CON", "T2L", "T2H", "PCON",
                     "IE", "IP", "P0", "P1", "P2", "P3", "PSW", "ACC", "SP"]
        apis_core = ["SCON = 0x50", "TMOD = (TMOD & 0x0F) | 0x20", "TH1 = 0xFD", "TL1 = 0xFD", "TR1 = 1",
                     "AUXR 配置 6T/波特率源（按 DS 位定义）", "ES = 1; EA = 1", "SBUF = c; while (!TI); TI = 0",
                     "void uart_isr(void) interrupt 4", "IT0 = 1; EX0 = 1", "sbit SCK = P1^5; sbit MOSI = P1^6; sbit MISO = P1^7; sbit CS = P1^1"]
    elif is_15:
        regs_core = ["P_SW1", "P_SW2", "SCON", "SBUF", "S2CON", "S2BUF", "AUXR", "T2H", "T2L", "SPCTL",
                     "SPSTAT", "SPDAT", "P0M0/P0M1", "P1M0/P1M1", "P2M0/P2M1", "P3M0/P3M1", "PCON", "IE", "IP"]
        apis_core = ["P_SW1 选择 UART/SPI 引脚（按 DS 位定义）", "SCON = 0x50", "SBUF = c; while (!TI); TI = 0",
                     "void uart_isr(void) interrupt 4", "SPCTL = 0x50（SPEN/MSTR，按 DS 核对）", "SPSTAT = 0xC0（清 SPIF/WCOL）",
                     "SPDAT = byte; while (!(SPSTAT & 0x80))", "P0M0/P0M1 配置推挽/开漏", "EA = 1; ES = 1",
                     "IT0 = 1; EX0 = 1"]
    else:
        regs_core = ["P_SW1", "P_SW2", "P_SW3", "SCON", "SBUF", "S2CON", "S2BUF", "S3CON", "S3BUF", "S4CON",
                     "S4BUF", "SPCTL", "SPSTAT", "SPDAT", "I2CCFG", "I2CMSCR", "I2CMSST", "I2CSLCR", "I2CSLSTA",
                     "AUXR", "T2H", "T2L", "P0M0/P0M1", "P1M0/P1M1", "IE", "IE2", "IP"]
        apis_core = ["P_SW2 |= 0x80（使能扩展 SFR 访问）", "SCON = 0x50", "SBUF = c; while (!TI); TI = 0",
                     "void uart_isr(void) interrupt 4", "S4CON/S4BUF 操作第 4 串口（按具体型号）", "SPCTL = 0x50（按 DS 核对）",
                     "SPSTAT = 0xC0", "SPDAT = byte; while (!(SPSTAT & 0x80))", "I2CCFG/I2CMSCR/I2CMSST 发起 I2C START/发送",
                     "P0M0/P0M1 配置推挽/开漏", "EA = 1; ES = 1"]
    if is_tool:
        regs_core = ["经典 8051 的 SCON/SBUF/TMOD/TCON/TH1/TL1/PCON/IE/IP", "增强型 8051 的 P_SW1/P_SW2、SPCTL/SPSTAT/SPDAT 与扩展 UART SFR（按型号）",
                     "扩展 SFR 访问控制 P_SW2（EAXFR，按具体型号）", "串口下载引脚 P3.0(RXD)/P3.1(TXD) 与冷启动电源",
                     "目标板复位/电源/晶振或 IRC 配置", "packihx/makebin/IHX/HEX 文件格式与校验", "Keil C51 工程 uvproj/uvopt 与输出 HEX",
                     "stcgal 协议/波特率/端口参数", "USB-TTL 驱动与 /dev/ttyUSB0 权限"]
        apis_core = ["sdcc --version", "sdcc -mmcs51 --model-large -o firmware.ihx main.c", "packihx firmware.ihx > firmware.hex",
                     "makebin -p firmware.ihx firmware.bin", "stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex",
                     "stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex", "uv4 -b project.uvproj -o build.log（Keil C51）",
                     "python3 -m serial.tools.miniterm /dev/ttyUSB0 115200"]
    cmds = meta_cmds(meta, ["picocom -b 115200 /dev/ttyUSB0", "sdcc --version"], 14)
    if is_tool:
        cmds = meta_cmds(meta, ["picocom -b 115200 /dev/ttyUSB0", "python3 -m serial.tools.miniterm /dev/ttyUSB0 115200"], 16)

    def mk(inst, errs, note, regs=None, apis=None):
        return B(inst, base_pins, regs or regs_core, apis or apis_core, errs, note, cmds)

    spi_kind = "硬件 SPI（SPCTL/SPSTAT/SPDAT，按 P_SW 切脚）" if spi_hw else "GPIO 软件 SPI（按 SCK/MOSI/MISO/CS 位翻转时序）"
    wifi = mk(
        f"{fam_tag} 无片内 Wi-Fi，本表经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 {sdk0} 的 SFR 串口驱动 + 行缓冲状态机运行；"
        f"{supp}",
        ["AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）", "AT 无响应（TX/RX 交叉/波特率/电平/共地）",
         "SCON RI/TI 未清导致串口卡死或重复进中断", "波特率误差过大（12T/1T 模式、晶振或定时器初值算错）",
         "5V 8051 与 3.3V 模组直连导致通信异常/损坏引脚", "模组 3.3V 供电不足导致复位（无 LDO/去耦）",
         "串口中断中处理 AT 行阻塞导致丢字节", "AT ERROR（命令集不匹配/未以 CRLF 结尾）"],
        "8051 接 ESP-AT 模组时 P3.0/P3.1 交叉连接并共地，5V 系统必须电平转换或分压到 3.3V，模组用独立 3.3V LDO 去耦；"
        "串口中断只收发字节/置标志，AT 行解析在主循环完成，波特率按晶振/IRC 与定时器模式重算并实测误差；SRAM/CODE 有限，限制命令行与 +IPD 缓冲长度；"
        "1T 增强型与经典 12T 的定时器/分频不同，按具体型号 DS 设置，下载时先断开模组避免 P3.0/P3.1 冲突。",
    )
    ble = mk(
        f"{fam_tag} 无片内 BLE，本表经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 {sdk0} SFR 串口驱动维护状态机与重试；"
        f"8051 只做 AT 行解析与 GPIO 控制，不运行蓝牙协议栈。",
        ["BLE 模组 AT 无响应（TX/RX/波特率/电平/共地）", "AT 返回 ERROR（命令集/广播数据格式错）",
         "广播数据超 31 字节（AD Structure 长度限制）", "广播停止后未重开（连接结束状态未处理）",
         "SCON 中断标志未清导致丢字节或重复进入", "模组供电跌落导致重启（射频峰值电流/去耦不足）",
         "5V 与 3.3V 电平不匹配导致串口异常", "STATE/EN 引脚未配置上拉/去抖"],
        "8051 外接 BLE AT 模组时 UART TX/RX 交叉并共地，5V 与 3.3V 必须电平转换；AT 命令 CRLF 结尾并等待 OK/ERROR，"
        "广播、连接与 GATT 通知由模组协议栈完成，主控只保存连接状态并在断线后重播；广播数据按 AD Structure 且不超过 31 字节；"
        "模组 3.3V 独立供电去耦，天线净空按规格书；8051 内存小，AT 行缓冲与状态表使用固定数组并在中断外解析。",
    )
    eth = mk(
        f"{fam_tag} 无内置以太网 MAC，本表经 {spi_kind} 外接 W5500 以太网控制器，主控访问 W5500 Socket 寄存器并通过 GPIO 控制 CS/INT/RST；"
        f"8051 与 3.3V W5500 之间必须 5V↔3.3V 电平转换。",
        ["W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/电平/供电错）", "SPI 时序不满足（软件 SPI 延时不足/CS 未拉低）" if not spi_hw else "SPI 模式/时钟相位错导致读写数据错位",
         "W5500 复位未完成或 PHY Link Down（网线/变压器）", "Socket 打开失败（Sn_CR 未清/端口被占用）",
         "Sn_IR 中断未清导致反复进 INT0/INT1", "TCP 连接超时（ARP 失败/对端未监听/路由错）",
         "8051 内部 RAM/XRAM 不足（Socket 缓冲/响应拼接溢出）", "5V GPIO 直连 3.3V W5500 损坏引脚（未电平转换）"],
        "8051 外接 W5500 时 SPI 模式 0，先低时钟读版本寄存器确认通信，CS 独立 GPIO 且事务全程拉低、SCK/MOSI 经电平转换到 3.3V；"
        "软件 SPI 需保证建立/保持时间与足够延时，硬件 SPI 则核对 SPCTL 的 CPOL/CPHA/位序与 P_SW 切脚；W5500 复位后等 PHY Link，写网络参数与 Socket 端口/模式，清 Sn_IR 后开中断；"
        "8051 内存有限，按小缓冲分块收发并限制同时打开的 Socket 数，调试先查版本寄存器回读与链路状态。",
    )
    thread = mk(
        f"{fam_tag} 无片内 IEEE 802.15.4，本表经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 {sdk0} 串口驱动解析事件并维护入网状态；"
        f"Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力。",
        ["模组 AT 无响应（TX/RX/波特率/电平/共地）", "入网失败（PAN ID/Channel/Master Key 不匹配）",
         "AT 返回 ERROR（命令集/参数格式错）", "SCON 接收溢出/标志未清导致事件丢失",
         "模组 NVM 未保存导致重启掉网", "模组供电跌落（射频峰值电流）",
         "边界路由器前缀/防火墙阻断 IPv6", "5V 与 3.3V 电平不匹配导致串口乱码"],
        "8051 外接 802.15.4/Thread 模组时 UART 交叉共地并做 5V↔3.3V 电平转换，先验证 AT/串口帧格式；Thread 入网需统一 Channel、PAN ID、Master Key 并对接边界路由器，"
        "入网成功后保存网络参数、断线退避重试；模组 3.3V 独立 LDO 去耦，天线净空按规格书；事件解析在固定小缓冲中完成，避免在中断中阻塞。",
    )
    lorawan = mk(
        f"{fam_tag} 无内置 Sub-GHz，本表经 {spi_kind} 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 {sdk0} 实现 SPI/UART 时序、状态机与重试；"
        f"射频与 LoRaWAN 协议栈由模组完成，8051 仅处理命令/事件与低功耗调度。",
        ["SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/电平/供电）", "SX1262 BUSY 常高（复位时序/晶振/供电）",
         "DIO1 中断未触发（IRQ 映射/引脚/未清 IRQ）", "LoRaWAN Join 失败（频段/AppKey/网关/天线）",
         "AT 模组响应解析错（CRLF/超时/缓冲）", "发射瞬时欠压复位（3.3V 峰值电流/去耦不足）",
         "8051 内存不足（LoRaWAN 会话/收发缓冲溢出）", "5V 与 3.3V LoRa 模组未电平转换"],
        "8051 外接 SX1262 时 SPI 模式 0 并先低时钟验证状态，CS/RESET/BUSY/DIO1 独立 GPIO 且 5V 侧做电平转换；软件 SPI 保证时序延时，"
        "RESET 时序与 BUSY 等待按数据手册，DIO1 触发后清 IRQ；LoRaWAN 按地区频段与占空比调度，OTAA 入网保存会话，Class A 上行后开 RX1/RX2；"
        "8051 资源紧张时优先用 LoRaWAN AT 模组，UART 行状态机处理响应；模组 3.3V 独立供电去耦，天线 50 Ω 匹配与净空按规格书。",
    )
    mqtt = mk(
        f"{fam_tag} 无片内 TCP/IP 与 MQTT 协议栈，本表经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，"
        f"主控以 {sdk0} 串口中断 + 固定行缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS。",
        ["AT+MQTTCONN 返回 ERROR（broker/端口/认证/网络未就绪）", "MQTT CONNACK 0x05（用户名密码/ACL 拒绝）",
         "MQTT CONNACK 0x02（Client ID 被拒绝）", "Keep Alive 超时断线（未发 PING 或主循环阻塞）",
         "AT+MQTTPUB ERROR（未连接/负载超长）", "串口行缓冲溢出（响应/订阅事件超出 8051 RAM）",
         "模组供电跌落重启导致掉线", "AT 命令未以 CRLF 结尾或未等待 OK"],
        "8051 经 ESP-AT 网关运行 MQTT 时先验证 115200/AT OK，再配置 Client ID/账号/Keep Alive 并连接；发布/订阅等待 OK 与事件行，"
        "固定小缓冲（建议 ≤128 B）与超时避免阻塞，long payload 分片或使用短主题；断线指数退避重连，QoS1 处理 PUBACK/重发；"
        "MQTT over TLS 走 8883 并配置模组 SSL 证书/时间；模组 3.3V 独立供电去耦，天线净空按规格书。",
    )
    tls = mk(
        f"{fam_tag} 不在 8-bit 8051 上原生运行 mbedTLS/TLS 栈，本表由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART=\"SSL\" 或 MQTT SSL），"
        f"主控只负责时间同步、证书槽位配置、主机名校验参数与握手失败重试。",
        ["AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存）", "TLS 握手失败（CA 链/主机名/设备时间不同步）",
         "证书过期或未设置 SNI", "模组证书槽位不足（旧证书未释放）", "时间未同步导致证书校验失败",
         "TLS 会话内存不足导致模组重启", "TLS alert handshake_failure（套件不兼容）", "未等建连完成就发送数据"],
        "8051 资源有限，TLS 应由外接 AT 模组/网关终止，主控先同步时间并配置 CA/主机名/SNI，使用 AT+CIPSTART=\"SSL\" 连接 443/8883；"
        "握手失败先查证书有效期、CA 链、主机名与端口，禁止关闭证书校验绕过；TLS 会话占用模组内存，限制并发并释放旧证书；"
        "UART 行解析使用小缓冲与超时，模组独立 3.3V 供电去耦，天线净空按规格书。",
    )
    network = mk(
        f"{fam_tag} 无片内 LwIP/IP 协议栈，本表经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），"
        f"主控以 {sdk0} 串口中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。",
        ["AT+CIPSTART ERROR（连接数满/端口错/网络未就绪）", "AT+CIPSEND ERROR（长度超限/未连接）",
         "+IPD 长度解析错导致数据错位", "多连接 ID 混用（CIPMUX/连接号不对应）",
         "AT 应答超时（模组忙/串口中断阻塞）", "心跳超时未重连（NAT 老化）",
         "串口环形缓冲溢出（8051 RAM 太小/处理过慢）", "模组供电跌落或电平不匹配导致串口异常"],
        "8051 的 TCP/UDP 网络通过外接 AT 网关实现：UART 中断写入小环形缓冲，主循环按 CRLF 解析响应、按十六进制解析 +IPD 长度并绑定连接 ID；"
        "命令队列一次只发一条并等待 OK/ERROR，超时重试，长连接加 Keepalive/应用心跳；RAM 小则限制并发连接与 payload，必要时用 W5500 分担协议栈；"
        "5V 8051 与 3.3V 模组必须电平转换并共地，模组 3.3V 独立 LDO 去耦，天线净空按规格书。",
    )
    return {"wifi": wifi, "ble": ble, "ethernet": eth, "thread": thread, "lorawan": lorawan,
            "mqtt": mqtt, "tls": tls, "network": network}


# ===================================================================== 7. MSP430
def _msp_build(key, variant, meta, d):
    label = meta["label"]
    sdk = meta["sdk"]
    sdk0 = sdk.split(" / ")[0]
    docv = meta["docver"].split(" / ")[0]
    fam_tag = f"{label}（{variant}）" if variant else label
    g2 = key == "msp430g2"
    tools = key == "msp430-tools"
    fr59 = key == "msp430fr59"
    supp = (f"{fam_tag} 为 16-bit MSP430 超低功耗 MCU（3.3V、LPM 模式与 USC/EnergyTrace 生态），无片内 Wi-Fi/BLE/Thread/LoRaWAN/以太网；"
            f"无线与网络均经 USCI/eUSCI UART/SPI 外接 3.3V 模组，TLS/MQTT 由 AT 网关或外接 W5500 方案承载。")
    if g2:
        supp = "MSP430G2 LaunchPad（G2553 等）使用 USCI_A0（UART/SPI）与 USCI_B0（SPI/I2C），3.3V 供电、LPM3/LPM4 低功耗；无片内无线/以太网，外接 ESP-AT/W5500/SX1262 模组。"
    elif fr59:
        supp = "MSP430FR59xx 为超低功耗 FRAM 系列（非易失存储用 FRAM），带 eUSCI_A0/B0、低功耗 LPM 与写等待配置；无片内无线/以太网，外接 3.3V 模组。"
    elif tools:
        supp = "MSP430 工具与低功耗子类覆盖 msp430-gcc/mspdebug/DriverLib/CCS/EnergyTrace，以及 SBW/JTAG/BSL 接线与低功耗测量；无线/网络经 USCI/eUSCI 外接模组。"
    own_pins = [p for p in meta.get("pins", []) if re.search(r"P[1-6]\.[0-7]|SBW|RST|TEST|VCC|VDD|GND|晶振|JTAG|BSL", p)]
    base_pins = dedup(own_pins[:5] + [
        "UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地）",
        "SPI SCK/MOSI/MISO/CS（USCI_B0/eUSCI_B0 或 A0 SPI 模式，独立 CS，3.3V）",
        "I2C SDA/SCL（USCI_B0，4.7k 上拉，外接状态屏/传感器）",
        "模块 EN/RST/STATE（GPIO 输出，默认上拉复位，STATE 可接输入/中断）",
        "模块 INT/READY（P1/P2 端口中断输入，边沿/电平按 PxIES/PxIFG 配置）",
        "3.3V LDO 与 100nF+10uF 去耦（射频模组峰值电流与 LPM 漏电测量）",
        "ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池）",
        "SBW RST/TEST（SBWTDIO/SBWTCK，MSP-FET/eZ-FET 调试烧录保留）",
        "RST/NMI 与供电跳帽（LaunchPad 隔离跳帽，低功耗测量时断开调试器）",
    ], 17)
    if tools:
        base_pins = dedup(base_pins + ["目标板 4-wire JTAG（TDO/TDI/TMS/TCK）或 2-wire SBW（SBWTDIO/SBWTCK）",
                                       "BSL UART TX/RX 与进入 BSL 的复位/按键时序（按具体型号 SLAU319）"], 19)
    if g2:
        regs_core = ["UCA0CTL0", "UCA0CTL1", "UCA0BR0", "UCA0BR1", "UCA0MCTL", "UCA0RXBUF", "UCA0TXBUF",
                     "IE2", "IFG2", "P1SEL", "P1SEL2", "TA0CTL", "TA0CCR0", "BCSCTL1", "DCOCTL", "WDTCTL",
                     "P1IES", "P1IE", "P1IFG"]
        apis_core = ["UCA0CTL1 |= UCSWRST", "UCA0CTL1 |= UCSSEL_2", "UCA0BR0 = 52; UCA0BR1 = 0", "UCA0MCTL = UCBRS_1",
                     "UCA0CTL1 &= ~UCSWRST", "UCA0TXBUF = c; while (!(IFG2 & UCA0TXIFG))", "UCA0RXBUF 读取",
                     "__bis_SR_register(LPM3_bits + GIE)", "__bic_SR_register_on_exit(LPM3_bits)",
                     "P1IES |= BIT3; P1IE |= BIT3", "TA0CCR0/TA0CTL 定时唤醒"]
    elif tools:
        regs_core = ["目标型号 UCA0/UCB0 或 eUSCI_A/B 控制/波特率/中断寄存器（按具体型号）", "PxSEL/PxSEL1/PxSEL2（USCI 引脚复用）",
                     "PMMCTL0/PMMCTL0_H（LPM 与电源管理，按型号）", "SFRIE1/SFRIFG1（中断/复位/NMI 标志）",
                     "UCSCTL4/UCSCTL5（时钟源与 LF 模式，按 F5/F6 等型号）", "BCSCTL1/DCOCTL（G2 时钟与 DCO）",
                     "SBW/JTAG 调试控制与 RST/NMI", "WDTCTL（看门狗）", "EnergyTrace/CCS 功耗采样配置",
                     "FRCTL0（FR59 非易失存储等待周期，按具体型号）" if fr59 else "非易失存储控制（按具体型号 DS，不跨系列套用）"]
        apis_core = ["msp430-gcc --version", "msp430-gcc -mmcu=目标型号 -Os -o firmware.elf main.c", "msp430-objcopy -O ihex firmware.elf firmware.hex",
                     "msp430-size firmware.elf", "mspdebug tilib 'prog firmware.elf'", "mspdebug rf2500 'prog firmware.elf'",
                     "mspdebug tilib gdb", "CCS EnergyTrace 测量电流/能量", "msp430-objdump -d firmware.elf", "SBW 接线 RST/TEST/GND/VCC"]
    else:
        regs_core = ["UCA0CTL1", "UCA0BRW", "UCA0MCTL", "UCA0IE", "UCA0IFG", "UCA0RXBUF", "UCA0TXBUF",
                     "UCA1CTL1", "UCA1BRW", "UCB0CTL0", "UCB0CTL1", "UCB0BRW", "UCB0I2CSA", "UCB0IE", "UCB0IFG",
                     "UCSCTL4", "UCSCTL5", "UCSCTL7", "PMMCTL0", "P3SEL", "P5SEL", "SFRIE1", "SFRIFG1",
                     "TA0CTL", "TA0CCR0", "WDTCTL", "FRCTL0" if fr59 else "PMMCTL0_H（LPM 解锁）"]
        if fr59:
            regs_core = [x for x in regs_core if x not in ("P3SEL", "P5SEL")] + ["P2SEL1", "P2SEL0"]
        apis_core = ["UCA0CTL1 |= UCSWRST", "UCA0CTL1 |= UCSSEL_2", "UCA0BRW = 52", "UCA0MCTL = UCBRS_1",
                     "UCA0CTL1 &= ~UCSWRST", "UCA0TXBUF = c; while (!(UCA0IFG & UCTXIFG))", "UCA0RXBUF 读取",
                     "UCA0IE |= UCRXIE", "__bis_SR_register(LPM3_bits + GIE)", "__bic_SR_register_on_exit(LPM3_bits)",
                     "UCB0CTL1 |= UCSWRST; UCB0BRW = 8", "UCB0I2CSA = addr; UCB0CTL1 |= UCTR | UCTXSTT",
                     "P1IES/P1IE/P1IFG 端口中断"]
        if fr59:
            apis_core = [x for x in apis_core if "P1IES" not in x] + ["P2IES/P2IE/P2IFG 端口中断（按 FR59 DS）"]
    cmds = meta_cmds(meta, ["minicom -D /dev/ttyACM0 -b 115200", "mspdebug tilib 'prog firmware.elf'",
                            "mspdebug rf2500 'prog firmware.elf'"], 14)
    if tools:
        cmds = meta_cmds(meta, ["minicom -D /dev/ttyACM0 -b 115200"], 14)

    def mk(inst, errs, note, regs=None, apis=None):
        return B(inst, base_pins, regs or regs_core, apis or apis_core, errs, note, cmds)

    wifi = mk(
        f"{fam_tag} 无片内 Wi-Fi，本表经 USCI/eUSCI UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 {sdk0} 寄存器/DriverLib 驱动实现行解析与重试；"
        f"{supp}",
        ["AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）", "AT 无响应（TX/RX 交叉/波特率/共地/电平）",
         "UCA0IFG 标志未清导致中断风暴或丢字节", "波特率误差大（ACLK/SMCLK 时钟源与调制器设置错）",
         "UCA0RXBUF 未及时读导致溢出（LPM 唤醒后未处理）", "模组 3.3V 供电跌落导致复位（无 LDO/去耦）",
         "LPM3 下 UART 时钟关闭导致 AT 接收丢失（需按型号选低功耗时钟/唤醒）", "AT ERROR（命令集不匹配/未 CRLF）"],
        "MSP430 接 ESP-AT 模组时 UART TX/RX 交叉共地并保持 3.3V 电平，先确认 115200 8N1 下 AT OK；USCI 波特率按 ACLK/SMCLK 与 UCA0BRW/UCA0MCTL 重算，"
        "时钟源精度与调制器设置决定误差；RX 中断保存字节/置标志，主循环解析 AT 行并维护连接状态；低功耗时注意 UART 时钟与 LPM 模式，唤醒后重开接收并处理溢出；"
        "模组 3.3V 独立 LDO 去耦、留峰值电流余量，天线净空按规格书，调试/低功耗测量时断开调试器。",
    )
    ble = mk(
        f"{fam_tag} 无片内 BLE，本表经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 {sdk0} 寄存器/DriverLib 维护状态机与重试；"
        f"不运行蓝牙协议栈，低功耗场景注意 LPM 与模组休眠电流。",
        ["BLE 模组 AT 无响应（TX/RX/波特率/共地/电平）", "AT 返回 ERROR（命令集/广播数据格式错）",
         "广播数据超 31 字节（AD Structure 长度限制）", "广播停止后未重开（连接结束状态未处理）",
         "UCA0IFG 未清导致丢字节/中断风暴", "模组供电跌落导致重启（射频峰值电流）",
         "LPM3 下 UART/时钟关闭导致事件丢失", "STATE/EN 引脚未配置上拉/去抖"],
        "MSP430 外接 BLE AT 模组时 UART TX/RX 交叉共地，3.3V 直连；AT 命令 CRLF 结尾并等待 OK/ERROR，广播、连接与 GATT 通知由模组完成；"
        "主控保存连接状态并在断线后重播，广播数据按 AD Structure 且不超过 31 字节；低功耗时 UCA0 时钟/中断与 LPM 模式按型号配置，唤醒后恢复接收并处理溢出；"
        "模组 3.3V 独立供电去耦、留峰值电流余量，天线净空按规格书。",
    )
    eth = mk(
        f"{fam_tag} 无内置以太网 MAC，本表经 USCI_B0/eUSCI_B0 SPI 外接 W5500 以太网控制器，主控以 {sdk0} 寄存器/DriverLib 访问 W5500 Socket 寄存器；"
        f"SPI 模式 0、CS/INT/RST 独立 GPIO，W5500 3.3V 与主控同电平共地。",
        ["W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错）", "SPI 模式/时钟相位错导致读写数据错位",
         "W5500 复位未完成或 PHY Link Down（网线/变压器）", "Socket 打开失败（Sn_CR 未清/端口被占用）",
         "Sn_IR 中断未清导致反复进 P1/P2 中断", "TCP 连接超时（ARP 失败/对端未监听/路由错）",
         "MSP430 RAM 不足（Socket 缓冲/响应拼接溢出）", "LPM 下 SPI/USCI 时钟关闭导致收发异常"],
        "MSP430 接 W5500 时 SPI 模式 0，先低时钟读版本寄存器确认通信，CS 独立 GPIO 并在事务全程拉低；USCI_B0/eUSCI_B0 的时钟源、分频与 CPOL/CPHA 按对应 DS 配置；"
        "W5500 复位后等 PHY Link，写网络参数与 Socket 端口/模式，清 Sn_IR 后再开中断；MSP430 RAM 有限，按小缓冲分块收发并限制同时打开 Socket；"
        "低功耗时确认 USCI 时钟与 LPM 唤醒路径，调试先查版本寄存器回读与 PHY Link。",
    )
    thread = mk(
        f"{fam_tag} 无片内 IEEE 802.15.4，本表经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 {sdk0} UART 驱动解析事件并维护入网状态；"
        f"Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力。",
        ["模组 AT 无响应（TX/RX/波特率/共地/电平）", "入网失败（PAN ID/Channel/Master Key 不匹配）",
         "AT 返回 ERROR（命令集/参数格式错）", "UCA0 接收溢出/标志未清导致事件丢失",
         "模组 NVM 未保存导致重启掉网", "模组供电跌落（射频峰值电流）",
         "边界路由器前缀/防火墙阻断 IPv6", "LPM 下时钟关闭导致串口事件丢失"],
        "MSP430 外接 802.15.4/Thread 模组时 UART TX/RX 交叉共地，3.3V 直连，先验证 AT/串口帧格式；Thread 入网需统一 Channel、PAN ID、Master Key 并对接边界路由器，"
        "入网成功后保存参数、断线退避重试；低功耗时 USCI 时钟/LPM 唤醒按型号配置，唤醒后处理溢出并恢复事件解析；模组 3.3V 独立 LDO 去耦，天线净空按规格书。",
    )
    lorawan = mk(
        f"{fam_tag} 无内置 Sub-GHz，本表经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 {sdk0} 寄存器/DriverLib 实现 SPI/UART 时序、状态机与低功耗调度；"
        f"射频与 LoRaWAN 协议栈由模组完成。",
        ["SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/供电）", "SX1262 BUSY 常高（复位时序/晶振/供电）",
         "DIO1 中断未触发（IRQ 映射/P1/P2 中断未清）", "LoRaWAN Join 失败（频段/AppKey/网关/天线）",
         "AT 模组响应解析错（CRLF/超时/缓冲）", "发射瞬时欠压复位（3.3V 峰值电流/去耦不足）",
         "LPM 下接收窗口错过（定时器/时钟漂移）", "天线驻波/净空差导致距离短"],
        "MSP430 外接 SX1262 时 SPI 模式 0 并先低时钟验证状态，CS/RESET/BUSY/DIO1 独立 GPIO；RESET 时序与 BUSY 等待按数据手册，DIO1 触发后清 IRQ；"
        "LoRaWAN 按地区频段与占空比调度，Class A 上行后开 RX1/RX2，低功耗时用 TA0/RTC 定时唤醒并确认时钟精度；"
        "若用 AT 模组则 UART 行状态机处理；模组 3.3V 独立供电去耦并留发射峰值余量，天线 50 Ω 匹配与净空按规格书。",
    )
    mqtt = mk(
        f"{fam_tag} 无片内 TCP/IP 与 MQTT 协议栈，本表经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，"
        f"主控以 {sdk0} UART 中断 + 小环形缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS。",
        ["AT+MQTTCONN 返回 ERROR（broker/端口/认证/网络未就绪）", "MQTT CONNACK 0x05（用户名密码/ACL 拒绝）",
         "MQTT CONNACK 0x02（Client ID 被拒绝）", "Keep Alive 超时断线（未发 PING 或 LPM 阻塞）",
         "AT+MQTTPUB ERROR（未连接/负载超长）", "UART 行缓冲溢出（响应/订阅事件超 RAM）",
         "模组供电跌落重启导致掉线", "AT 命令未以 CRLF 结尾或未等待 OK"],
        "MSP430 经 ESP-AT 网关运行 MQTT 时先验证 115200/AT OK，再配置 Client ID/账号/Keep Alive 并连接；发布/订阅等待 OK 与事件行，"
        "用固定小缓冲（建议 128–256 B）与超时避免阻塞，长 payload 分片或使用短主题；断线指数退避重连，QoS1 处理 PUBACK/重发；"
        "MQTT over TLS 走 8883 并配置模组 SSL 证书/时间；模组 3.3V 独立供电去耦，低功耗时管理模组休眠与主控 LPM。",
    )
    tls = mk(
        f"{fam_tag} 不在 16-bit MSP430 上原生运行 mbedTLS/TLS 栈，本表由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART=\"SSL\" 或 MQTT SSL），"
        f"主控只负责时间同步、证书槽位配置、主机名校验参数与握手失败重试。",
        ["AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存）", "TLS 握手失败（CA 链/主机名/设备时间不同步）",
         "证书过期或未设置 SNI", "模组证书槽位不足（旧证书未释放）", "时间未同步导致证书校验失败",
         "TLS 会话内存不足导致模组重启", "TLS alert handshake_failure（套件不兼容）", "未等建连完成就发送数据"],
        "MSP430 资源有限，TLS 应由外接 AT 模组/网关终止，主控先同步时间并配置 CA/主机名/SNI，使用 AT+CIPSTART=\"SSL\" 连接 443/8883；"
        "握手失败先查证书有效期、CA 链、主机名与端口，禁止关闭证书校验绕过；TLS 会话占用模组内存，限制并发并释放旧证书；"
        "UART 行解析使用小缓冲与超时，模组 3.3V 独立供电去耦，低功耗测量时注意模组休眠与主控 LPM。",
    )
    network = mk(
        f"{fam_tag} 无片内 LwIP/IP 协议栈，本表经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），"
        f"主控以 {sdk0} UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。",
        ["AT+CIPSTART ERROR（连接数满/端口错/网络未就绪）", "AT+CIPSEND ERROR（长度超限/未连接）",
         "+IPD 长度解析错导致数据错位", "多连接 ID 混用（CIPMUX/连接号不对应）",
         "AT 应答超时（模组忙/串口中断阻塞）", "心跳超时未重连（NAT 老化）",
         "UART 环形缓冲溢出（RAM 小/处理过慢）", "LPM 下时钟关闭导致串口数据丢失"],
        "MSP430 的 TCP/UDP 网络通过外接 AT 网关实现：UART 中断写入环形缓冲，主循环按 CRLF 解析响应、按十六进制解析 +IPD 长度并绑定连接 ID；"
        "命令队列一次只发一条并等待 OK/ERROR，超时重试，长连接加 Keepalive/应用心跳；RAM 小则限制并发连接与 payload，必要时改用 W5500 分担协议栈；"
        "模组 3.3V 独立 LDO 去耦，低功耗时管理主控 LPM 与模组休眠/唤醒，天线净空按规格书。",
    )
    return {"wifi": wifi, "ble": ble, "ethernet": eth, "thread": thread, "lorawan": lorawan,
            "mqtt": mqtt, "tls": tls, "network": network}


# ===================================================================== 8. Linux 开发板
_LINUX_NET = {
    "wifi": ["nmcli device wifi list", "wpa_cli -i wlan0 status", "iw dev wlan0 link", "sudo iw reg set CN",
             "sudo wpa_supplicant -B -i wlan0 -c /etc/wpa_supplicant/wpa_supplicant.conf",
             "sudo systemctl restart wpa_supplicant", "ip -br addr show wlan0", "ping -I wlan0 -c 3 1.1.1.1",
             "sudo tcpdump -i wlan0 -nn -c 20", "dmesg | grep -i firmware | tail -5"],
    "ble": ["bluetoothctl list", "bluetoothctl show", "btmgmt info", "bluetoothctl devices",
            "bluetoothctl info AA:BB:CC:DD:EE:FF", "sudo hciconfig hci0 up", "rfkill list bluetooth",
            "journalctl -u bluetooth -n 50 --no-pager", "sudo btmon -w /tmp/btmon.log", "busctl tree org.bluez"],
    "ethernet": ["ip -br addr", "ip link show eth0", "ethtool eth0", "ethtool -S eth0", "ip route",
                 "ping -c 3 1.1.1.1", "sudo tcpdump -i eth0 -nn -c 20", "iperf3 -c 192.168.1.10 -t 5",
                 "nmcli device status", "sudo systemctl status systemd-networkd --no-pager"],
    "thread": ["ip -br addr", "ip -6 route", "ot-ctl state", "ot-ctl thread ifconfig up", "ot-ctl netdata show",
               "sudo otbr-agent -I wpan0 -B wlan0 -v", "sudo systemctl status otbr-agent --no-pager",
               "dmesg | grep -i ieee802154 | tail -5", "sudo tcpdump -i wpan0 -nn -c 20",
               "journalctl -u otbr-agent -n 50 --no-pager"],
    "lorawan": ["ls -l /dev/ttyUSB* /dev/ttyACM* 2>/dev/null", "lsusb", "dmesg | grep -i ch341 | tail -5",
                "sudo systemctl status chirpstack-gateway-bridge --no-pager",
                "journalctl -u chirpstack-gateway-bridge -n 50 --no-pager", "ls /dev/spidev* 2>/dev/null",
                "python3 -m serial.tools.miniterm /dev/ttyUSB0 115200", "ip -br addr",
                "sudo tcpdump -i eth0 -nn udp port 1700 -c 20", "mosquitto_sub -h localhost -t 'gateway/#' -v -C 1"],
    "mqtt": ["mosquitto_sub -h broker.local -p 1883 -t 'dev/#' -v -C 1",
             "mosquitto_pub -h broker.local -p 1883 -t dev/test -m hello -q 1",
             "mosquitto_sub -h broker.local -p 8883 --cafile /etc/ssl/certs/ca-certificates.crt -t 'dev/#' -C 1",
             "sudo tcpdump -i eth0 -nn port 1883 -c 20", "ss -tnp | grep 1883",
             "python3 -c \"import paho.mqtt.client as mqtt; print(mqtt.__version__)\"",
             "curl -sS -o /dev/null -w '%{http_code}\\n' https://broker.local/",
             "journalctl -u mosquitto -n 50 --no-pager", "ip route", "ping -c 3 broker.local"],
    "tls": ["openssl version", "date -u",
            "echo | openssl s_client -connect broker.local:8883 -servername broker.local -CAfile /etc/ssl/certs/ca-certificates.crt -brief",
            "curl -vI https://broker.local/ 2>&1 | tail -20", "openssl x509 -in /etc/ssl/certs/ca-certificates.crt -noout -dates",
            "sudo update-ca-certificates --fresh", "ss -tnp | grep 8883", "journalctl -u mosquitto -n 50 --no-pager",
            "openssl verify -CAfile /etc/ssl/certs/ca-certificates.crt /etc/ssl/certs/ca-certificates.crt",
            "sudo tcpdump -i eth0 -nn port 8883 -c 20"],
    "network": ["ip -br addr", "ip route", "ss -lntup", "ping -c 3 1.1.1.1", "resolvectl query example.com",
                "curl -sS -o /dev/null -w '%{http_code}\\n' https://example.com", "sudo tcpdump -i eth0 -nn -c 20",
                "iperf3 -c 192.168.1.10 -t 5", "sudo nft list ruleset", "sudo tc qdisc show dev eth0",
                "ip netns list", "sudo journalctl -u systemd-networkd -n 50 --no-pager"],
}


def _linux_board_extra(key, variant):
    v = (variant or "").upper()
    extra = []
    if key == "rpi":
        extra = ["raspi-config nonint get_wifi_country", "vcgencmd get_throttled", "dmesg | grep -i brcmfmac | tail -5",
                 "sudo systemctl restart wpa_supplicant", "sudo systemctl restart bluetooth"]
    elif key == "rockchip":
        extra = ["nmcli device status", "sudo systemctl restart NetworkManager",
                 "fw_printenv 2>/dev/null | head -5", "dmesg | grep -i dwc3 | tail -5"]
    elif key == "allwinner":
        extra = ["nmcli device status", "sudo systemctl restart NetworkManager",
                 "dmesg | grep -i sunxi | tail -5", "xfel version"]
    elif key == "other-sbc":
        if "JETSON" in v:
            extra = ["sudo nvpmodel -q", "sudo /opt/nvidia/jetson-io/jetson-io.py", "dmesg | grep -i tegra | tail -5"]
        elif "BEAGLEBONE" in v:
            extra = ["config-pin -q P9.12", "config-pin P9.12 gpio", "dmesg | grep -i cpsw | tail -5"]
        elif "LICHEE" in v or "MANGO" in v:
            extra = ["nmcli device status", "dmesg | grep -i sunxi | tail -5", "xfel version"]
        else:
            extra = ["nmcli device status", "dmesg | grep -i wifi | tail -5", "armbian-config --help 2>/dev/null | head -5"]
    else:
        extra = ["wpa_cli -v", "iw --version", "bluetoothctl --version", "ethtool --version",
                 "tcpdump --version", "ip -V", "openssl version", "nft --version", "iperf3 --version",
                 "resolvectl --version"]
    return extra


def _linux_build(key, variant, meta, d):
    label = meta["label"]
    sdk = meta["sdk"]
    sdk0 = sdk.split(" / ")[0]
    docv = meta["docver"].split(" / ")[0]
    fam_tag = f"{label}（{variant}）" if variant else label
    if key == "rpi":
        supp = (f"{fam_tag} 运行 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12）或 Ubuntu 24.04，Wi-Fi 由 wpa_supplicant/NetworkManager + 板载驱动管理，"
                "BLE 由 BlueZ 管理，以太网由 systemd-networkd/NetworkManager 管理；Thread/LoRaWAN 通过 USB 协调器/网关或串口模组扩展。")
    elif key == "rockchip":
        supp = (f"{fam_tag} 运行 Debian/Ubuntu Armbian 或 Rockchip BSP/mainline 6.1/6.6，网络由 wpa_supplicant/NetworkManager/ethtool 管理，"
                "BLE 由 BlueZ、Thread 由 USB 802.15.4 协调器 + otbr-agent、LoRaWAN 由 USB/串口网关扩展。")
    elif key == "allwinner":
        supp = (f"{fam_tag} 运行 Armbian/Tina Linux（mainline 6.1/6.6 或厂商 BSP），网络由 wpa_supplicant/NetworkManager/ethtool 管理，"
                "BLE 由 BlueZ、Thread 由 USB 802.15.4 协调器 + otbr-agent、LoRaWAN 由 USB/串口网关扩展；具体 Wi-Fi 模组驱动按板型核对。")
    elif key == "other-sbc":
        supp = (f"{fam_tag} 运行 Debian/Ubuntu Armbian、BeagleBoard Debian 或 NVIDIA JetPack（按板卡），网络由 wpa_supplicant/NetworkManager/ethtool 管理，"
                "BLE 由 BlueZ、Thread/LoRaWAN 由 USB 协调器/网关扩展；不同板卡的驱动、接口名与工具按板级文档核对。")
    else:
        supp = (f"{fam_tag} 为 Linux 6.6/6.12 用户态网络工具与子系统口径：wpa_supplicant/iw/NetworkManager 管理 Wi-Fi，BlueZ/btmgmt 管理 BLE，"
                "ip/ethtool/systemd-networkd 管理以太网，otbr-agent/ot-ctl 管理 Thread，ChirpStack/USB 串口管理 LoRaWAN，mosquitto/openssl 管理 MQTT/TLS。")
    own_pins = [p for p in meta.get("pins", []) if re.search(r"物理|排针|USB|以太网|GPIO|UART|I2C|SPI|电源|3\.3V|5V|GND|天线|LED|按键|调试", p)]
    base_pins = dedup(own_pins[:6] + [
        "板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明）",
        "RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计）",
        "USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格）",
        "40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用）",
        "40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO）",
        "3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地）",
        "调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地）",
        "USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配）",
    ], 16)
    if key == "linux-tools":
        base_pins = dedup([
            "USB Wi-Fi 网卡接口（wlan0，按芯片驱动与固件）",
            "USB BLE 适配器接口（hci0，BlueZ 支持）",
            "USB 以太网/4G 网卡接口（eth0/wwan0，按驱动与 ModemManager）",
            "USB 802.15.4 协调器（wpan0，otbr-agent）",
            "USB/串口 LoRa 网关（/dev/ttyUSB0，ChirpStack/AT 模组）",
            "板载/外接天线与射频净空（按网卡型号，延长馈线注意损耗）",
            "3.3V/5V/GND 与 USB 供电（外接网卡峰值电流与 USB 供电能力核对）",
            "调试串口/SSH 管理口（3.3V USB-TTL 或以太网，115200 8N1）",
        ], 12)

    def cmd_for(dom):
        extra = list(_LINUX_NET[dom]) + _linux_board_extra(key, variant)
        if key == "linux-tools":
            # 工具链页面优先工具版本/帮助命令
            extra = _linux_board_extra(key, variant) + list(_LINUX_NET[dom])
        return meta_cmds(meta, extra, 16)

    def mk(inst, dom, regs, apis, errs, note):
        return B(inst, base_pins, regs, apis, errs, note, cmd_for(dom))

    wifi = mk(
        f"{fam_tag} 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，"
        f"用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；{sdk0} 负责驱动/固件按板型匹配。",
        "wifi",
        ["/sys/class/net/wlan0", "/sys/class/ieee80211", "/etc/wpa_supplicant/wpa_supplicant.conf",
         "/etc/NetworkManager/system-connections/", "nl80211 控制接口（iw dev）", "rfkill 开关与 /dev/rfkill",
         "dmesg 驱动/固件日志", "/sys/kernel/debug/ieee80211（按内核配置）", "/proc/net/wireless"],
        ["wpa_supplicant", "wpa_cli", "iw dev", "iw reg set", "nmcli device wifi list", "nmcli connection up",
         "ip link set wlan0 up", "dhcpcd wlan0 / dhclient", "rfkill unblock wifi", "sudo tcpdump -i wlan0"],
        ["wlan0: CTRL-EVENT-DISCONNECTED reason=15（4-way handshake 超时/密码/AP 兼容）", "wlan0: CTRL-EVENT-DISCONNECTED reason=3（AP 踢线/信号弱）",
         "rfkill: WLAN soft blocked（rfkill list 显示 blocked）", "wpa_supplicant: Could not read interface wlan0 flags（接口未起/驱动未加载）",
         "wpa_supplicant: No such device（固件缺失/驱动未绑定/设备未识别）", "No DHCPOFFERS received（热点无 DHCP/信道或关联失败）",
         "iw reg get 显示 00（未设置法规域，5 GHz 信道受限）", "Temporary failure in name resolution（DNS 未配置/代理）",
         "WPA3-SAE 握手失败（AP 模式/驱动不支持 SAE 或密码错误）", "信道干扰/吞吐低（同频 AP 多、天线净空或带宽配置）"],
        "Linux SBC 的 Wi-Fi 由内核驱动 + wpa_supplicant/NetworkManager 管理，先 dmesg/journalctl 确认固件与接口出现，再用 iw dev/wpa_cli 看扫描、关联与断开 reason；"
        "wpa_supplicant 配置文件用 wpa_passphrase 生成 PSK，5 GHz 需正确国家代码与驱动支持；rfkill 软/硬阻塞、接口未 up、DHCP 未分配与 DNS 配置是常见链路；"
        "板载天线净空与金属屏蔽罩/散热片位置会影响 RSSI，吞吐测试用 iperf3 并同时看信号/重传；USB 网卡注意供电与驱动固件，量产禁用开放热点与默认密码。",
    )
    ble = mk(
        f"{fam_tag} 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；"
        f"内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性。",
        "ble",
        ["/sys/class/bluetooth/hci0", "D-Bus org.bluez（/org/bluez/hci0）", "bluetoothd 服务与 /etc/bluetooth/main.conf",
         "rfkill 蓝牙开关", "btmon 监控日志", "journalctl -u bluetooth", "BlueZ GATT 特性缓存 /var/lib/bluetooth/",
         "/dev/ttyUSB0 或 UART HCI（外接控制器按驱动）", "内核 HCI 驱动与固件"],
        ["bluetoothctl", "btmgmt", "bluetoothctl scan on", "bluetoothctl devices", "bluetoothctl info",
         "org.bluez.Adapter1.StartDiscovery", "org.bluez.Device1.Pair", "org.bluez.GattCharacteristic1.WriteValue",
         "org.bluez.GattCharacteristic1.StartNotify", "sudo hciconfig hci0 up"],
        ["bluetoothd: No default controller available（适配器未识别/驱动未加载/rfkill 关闭）", "org.bluez.Error.NotReady（适配器未上电/未 unblock）",
         "org.bluez.Error.AuthenticationFailed（配对/密钥/IO 能力不匹配）", "org.bluez.Error.NotAuthorized（未配对/未信任/GATT 权限）",
         "hci0: Opcode 0x... failed（固件/控制器命令失败）", "rfkill list bluetooth 显示 Soft blocked",
         "bluetoothctl scan on 无设备（未设 discoverable/扫描超时/控制器忙）", "GATT 通知未收到（未 StartNotify/未启用 CCCD/MTU 小）",
         "连接频繁断开（控制器省电/2.4 GHz 干扰/距离）", "btmon 无 HCI 日志（未启用监控/权限不足）"],
        "Linux BLE 的常见路径是 BlueZ 的 bluetoothd + D-Bus，先在 bluetoothctl 里 power on/scan on 验证适配器，再配对与访问 GATT；"
        "无默认控制器时检查驱动、固件、rfkill 与 hci0 是否存在；配对失败核对 IO 能力与代理（agent）设置，GATT 读写需先连接并启用通知；"
        "BLE 与 2.4 GHz Wi-Fi 共存会争用天线/频段，吞吐与连接稳定性用 btmon/空口抓包定位；生产环境设置配对策略、关闭未用可发现性并保护密钥。",
    )
    eth = mk(
        f"{fam_tag} 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，使用 ip/ethtool 检查 Link、速率、双工与统计，"
        f"通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性。",
        "ethernet",
        ["/sys/class/net/eth0", "/sys/class/net/eth0/carrier", "/sys/class/net/eth0/speed", "/sys/class/net/eth0/duplex",
         "/etc/systemd/network/*.network", "/etc/NetworkManager/system-connections/", "ethtool -S eth0 统计寄存器",
         "/proc/net/dev", "/sys/class/net/eth0/statistics/", "dmesg 网卡/PHY 驱动日志"],
        ["ip link set eth0 up", "ip addr add 192.168.1.20/24 dev eth0", "ip route add default via 192.168.1.1",
         "ethtool eth0", "ethtool -s eth0 speed 1000 duplex full autoneg on", "nmcli connection up eth0",
         "systemctl restart systemd-networkd", "udhcpc -i eth0 / dhclient eth0", "ping -I eth0 -c 3 1.1.1.1",
         "sudo tcpdump -i eth0 -nn -c 20"],
        ["ethtool: Link is down（网线未插/变压器/PHY 复位/驱动绑定错）", "RTNETLINK answers: Network is unreachable（无路由/默认网关未设）",
         "ethtool 显示 Speed 100Mb/s 而非 1Gb/s（网线/对端/变压器/协商）", "DHCP 超时未获地址（无 DHCP 服务/网桥/接口未 up）",
         "dmesg 报 PHY 初始化失败或 MDIO 超时", "RX/TX 丢包增加（电缆质量/地回流/电源噪声）",
         "MAC 地址冲突或随机化导致 DHCP 异常（NetworkManager 配置）", "systemd-networkd: Could not bring up interface（配置文件名/权限/匹配错）",
         "防火墙拦截导致 ping 通但 TCP 不通（nft/iptables 规则）", "网口/变压器发热或 PoE 供电不足（按板型 PoE 能力）"],
        "Linux 以太网排查按物理层→MAC 统计→IP/路由→防火墙→应用顺序：先 ip link/ethtool 看 Link、速率、双工与丢包，再 ip addr/route 看地址与默认网关，"
        "随后用 ping/tcpdump 验证 ARP 与 TCP；千兆需要 Cat5e+ 与四对线，100M 常见于线序/变压器/对端配置；systemd-networkd 配置放 /etc/systemd/network 且文件名 .network，"
        "NetworkManager 与 systemd-networkd 不要同时管理同一接口；PoE 受电按板型与供电预算确认，RJ45 变压器中心抽头与隔离按参考设计。",
    )
    thread = mk(
        f"{fam_tag} 若作为 Thread 边界路由器，使用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；"
        f"Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网。",
        "thread",
        ["/sys/class/net/wpan0", "otbr-agent 服务与 /etc/otbr/", "ot-ctl 控制套接字", "/var/lib/otbr/（按安装）",
         "ip -6 route / ip -6 addr", "avahi/mDNS（_meshcop._udp、_matter._tcp）", "dmesg ieee802154/驱动日志",
         "journalctl -u otbr-agent", "USB 802.15.4 协调器 /dev/ttyUSB0 或 /dev/ttyACM0", "防火墙对 UDP 19788/5353 等规则"],
        ["ot-ctl state", "ot-ctl thread ifconfig up", "ot-ctl netdata show", "ot-ctl dataset init new",
         "ot-ctl dataset commit active", "ot-ctl ifconfig up", "ot-ctl thread start", "sudo otbr-agent -I wpan0 -B wlan0 -v",
         "ip -6 route", "sudo tcpdump -i wpan0"],
        ["otbr-agent 启动失败（wpan0 不存在/协调器固件不匹配/权限）", "ot-ctl: Failed to connect（otbr-agent 未运行/套接字路径错）",
         "Thread 网络未 form/attach（dataset 未提交或 Channel/PAN ID 不匹配）", "IPv6 前缀未下发（OTBR 未配置 NAT64/SLAAC/上游 RA）",
         "节点无法入网（Master Key/Channel/PAN ID/Commissioner 不一致）", "mDNS 看不到边界路由器（avahi 未运行/防火墙拦 UDP 5353）",
         "wpan0 收包失败（USB 协调器供电/驱动/固件版本）", "Matter 配网超时（设备未进入配网模式/蓝牙辅助失败）",
         "边界路由器回程网络断开导致 Thread 断网", "多个边界路由器前缀冲突/路由环路（需要统一 dataset/优先级）"],
        "Linux 主机做 Thread 边界路由器时需 USB 802.15.4 协调器（wpan0）、otbr-agent 与 Wi-Fi/以太网回程，先 ot-ctl state 看角色与 dataset，再查 IPv6 前缀/路由与 mDNS；"
        "Thread 网络 dataset（Channel、PAN ID、Master Key、Network Name）必须与节点一致，Matter 配网还需蓝牙辅助与 mDNS 可达；"
        "防火墙放行 mDNS/Thread 相关 UDP 与 IPv6 转发，多个边界路由器注意前缀与路由优先级；节点低功耗与抓包用 ot-ctl netdata show/空口 Sniffer。",
    )
    lorawan = mk(
        f"{fam_tag} 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，"
        f"或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行。",
        "lorawan",
        ["/dev/ttyUSB0 /dev/ttyACM0（USB-UART LoRa 模组）", "/dev/spidev*（SPI 集中器，按驱动与 overlay）",
         "ChirpStack Gateway Bridge 配置 /etc/chirpstack-gateway-bridge/", "ChirpStack Network Server 配置与 PostgreSQL/Redis 依赖",
         "systemd 服务 chirpstack-gateway-bridge/chirpstack", "MQTT 主题 gateway/+/event/+（按 Bridge 版本）",
         "UDP 1700 Semtech packet forwarder 端口（如使用）", "dmesg/usbserial/ch341 驱动日志", "ip -br addr 与防火墙规则"],
        ["chirpstack-gateway-bridge", "chirpstack", "systemctl status chirpstack-gateway-bridge", "journalctl -u chirpstack-gateway-bridge",
         "mosquitto_sub -t 'gateway/#' -v", "python3 -m serial.tools.miniterm /dev/ttyUSB0 115200", "lsusb", "ls /dev/spidev*",
         "tcpdump -i eth0 -nn udp port 1700"],
        ["/dev/ttyUSB0 不存在（USB 转串口驱动未加载/线缆/供电）", "chirpstack-gateway-bridge 启动失败（配置/网关 ID/端口/证书）",
         "网关未显示在线（Gateway ID 不匹配/MQTT broker 不可达/密钥错误）", "节点 Join 失败（频段/网关信道/AppKey/天线）",
         "上下行延迟大或丢包（网络/UDP 1700/MQTT QoS/网关负载）", "LoRa 集中器 SPI 未识别（overlay/驱动/供电/复位）",
         "串口权限不足 Permission denied（用户未加入 dialout 组）", "MQTT 连接被拒绝（broker 认证/证书/端口 1883/8883）"],
        "Linux 主机运行 LoRaWAN 网关时先确认 gateway ID、频段与区域参数（EU868/US915/CN470/AS923 等）正确，ChirpStack Gateway Bridge 通过 MQTT 或 UDP 1700 与网络服务器通信；"
        "USB 串口模组需 dialout 权限与正确波特率，集中器 SPI 需 overlay/复位与供电；节点 Join 失败先看网关日志是否有上行，再核对 AppKey/DevEUI、信道与天线；"
        "网关服务用 systemd 管理并持久化日志，生产环境启用 TLS MQTT 与防火墙白名单，注意 INT 与发射时的电源/散热。",
    )
    mqtt = mk(
        f"{fam_tag} 在 Linux 用户态使用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），"
        f"可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883。",
        "mqtt",
        ["/etc/mosquitto/mosquitto.conf（broker 或客户端配置，按角色）", "/etc/ssl/certs/ca-certificates.crt（CA 信任库）",
         "systemd 服务 mosquitto 与 journald 日志", "MQTT 端口 1883/8883 与 TLS 证书/私钥路径",
         "systemd-tmpfiles/持久化会话（按 broker 配置）", "MQTT 主题层级 dev/#、gateway/# 等",
         "paho-mqtt 客户端连接配置", "tcpdump 抓包端口 1883/8883", "防火墙 nftables 规则"],
        ["mosquitto_pub", "mosquitto_sub", "mosquitto_new()", "mosquitto_connect()", "mosquitto_publish()",
         "mosquitto_subscribe()", "mosquitto_loop_forever()", "paho.mqtt.client.Client()", "Client.connect()",
         "Client.publish()", "Client.subscribe()", "Client.loop_forever()"],
        ["mosquitto_pub: Connection refused（broker 未启动/端口/防火墙）", "MQTT CONNACK 0x05（用户名密码/ACL 拒绝）",
         "MQTT CONNACK 0x02（Client ID 被拒绝）", "TLS 证书校验失败（CA/时间/主机名/SNI）",
         "订阅收不到消息（主题通配符/ACL/QoS/Retain 配置）", "Keep Alive 超时断线（网络/NAT/客户端阻塞）",
         "QoS1 消息重复（PUBACK 丢失/客户端重发）", "mosquitto 服务启动失败（配置文件语法/权限/端口占用）",
         "大 payload 被 broker 限制（message_size_limit/内存）", "mTLS 客户端证书未配置或私钥权限错误"],
        "Linux 上 MQTT 客户端与服务端都可本地运行：发布/订阅用 mosquitto_pub/sub 或 paho-mqtt，broker 用 mosquitto；"
        "排查先 ssh/本地连 broker 端口、看 CONNACK 返回码与 ACL/用户名密码，再查主题通配符与 QoS；MQTT over TLS 用 8883 与 CA 校验，"
        "Client ID 不能重复，遗嘱/Retain 用于离线状态与最后值；systemd 管理服务并轮转日志，防火墙只放行必要端口，生产禁用匿名访问。",
    )
    tls = mk(
        f"{fam_tag} 使用 OpenSSL 用户态库/命令行与系统 CA 信任库校验证书，curl/openssl s_client 验证 HTTPS/MQTT over TLS；"
        f"服务端可配置 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验。",
        "tls",
        ["/etc/ssl/certs/ca-certificates.crt 与 /etc/ssl/certs/", "/etc/ssl/private/（私钥权限 600）",
         "/etc/ssl/openssl.cnf", "systemd-timesyncd/chrony 时间同步状态", "systemd-tmpfiles/证书自动续期 timer（按部署）",
         "TLS 端口 443/8883 与 nftables 规则", "openssl s_client 输出链/握手摘要", "curl -v 的握手/证书日志",
         "journalctl -u mosquitto/nginx 等 TLS 服务日志", "SNI/主机名与证书 SAN 对照"],
        ["openssl s_client", "openssl x509", "openssl verify", "openssl version", "update-ca-certificates",
         "curl -vI", "SSL_CTX_new()", "SSL_CTX_load_verify_locations()", "SSL_new()", "SSL_connect()",
         "SSL_write()", "SSL_read()", "SSL_CTX_free()", "SystemTime/chrony 时间同步"],
        ["certificate verify failed（CA 链不完整/自签名未信任/主机名不匹配）", "certificate has expired（设备时间错误/证书过期）",
         "SSL_connect: wrong version number（连到明文端口/代理 TLS 终止配置错）", "tlsv1 alert handshake failure（版本/套件不兼容）",
         "SNI 缺失导致服务器返回错误证书（s_client 未带 -servername）", "self-signed certificate in certificate chain（内部 CA 未安装）",
         "mTLS 客户端证书未发送或私钥权限错误（403/alert bad certificate）", "Let's Encrypt 续期失败（80/443 验证/ACME 客户端）",
         "时间偏差超过有效期窗口（timesyncd/chrony 未同步）", "CA 信任库未更新（update-ca-certificates 未执行/重启服务）"],
        "Linux TLS 排查用 openssl s_client -connect host:port -servername host -CAfile ... 与 openssl x509 -dates 检查链/有效期/SAN，先确认系统时间与 SNI，再看套件/版本；"
        "curl 报错结合 -v 看是 CA、主机名还是代理证书；服务器证书应包含完整链并自动续期，mTLS 客户端证书/私钥权限 600 且服务加载正确；"
        "OpenSSL 默认禁用旧协议，内网旧设备需升级而非降级；生产环境不要关闭证书校验，抓包可用 SSLKEYLOGFILE 仅限受控调试。",
    )
    network = mk(
        f"{fam_tag} 使用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；"
        f"应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位问题。",
        "network",
        ["/sys/class/net/ 与 /proc/net/dev", "/proc/net/tcp、/proc/net/udp、/proc/net/route",
         "ip route / 路由表与策略路由", "resolv.conf 与 systemd-resolved 配置", "nftables 规则集 /etc/nftables.conf",
         "systemd-networkd .network/.netdev 配置", "tcpdump/tshark 抓包与 pcap 文件", "tc qdisc/netem 弱网规则",
         "网络命名空间 /var/run/netns/ 或 ip netns", "journalctl/dmesg 网络驱动日志"],
        ["ip -br addr", "ip route", "ss -lntup", "ping -c 3", "resolvectl query", "curl -sS -o /dev/null -w '%{http_code}'",
         "tcpdump -i eth0 -nn", "nft list ruleset", "iperf3 -c", "tc qdisc add dev eth0 root netem delay 50ms",
         "socket()", "connect()", "bind()", "listen()", "accept()", "send()", "recv()", "poll()", "setsockopt()", "getaddrinfo()"],
        ["Network is unreachable（无默认路由/接口未 up/策略路由错）", "Temporary failure in name resolution（DNS 未配置/resolved 未运行）",
         "Connection refused（对端未监听/端口映射/防火墙 REJECT）", "Connection timed out（路由丢弃/防火墙 DROP/对端不可达）",
         "ss 显示 SYN-SENT 堆积（对端不可达/半开扫描/防火墙）", "tcpdump: eth0: That device is not up（接口未启用/名称错）",
         "iperf3: unable to connect to server（端口/防火墙/路由）", "nft: syntax error（规则语法/内核模块/权限）",
         "tc netem 不生效（qdisc 已存在/接口名错/未加 root）", "socket 返回 EMFILE/ENFILE（文件描述符耗尽/未关闭连接）",
         "ping 通但 HTTPS 失败（代理/MTU/TLS/防火墙 443）", "IPv6 优先导致连接超时（路由/防火墙/禁用 IPv6 策略）"],
        "Linux 网络排查按链路/接口（ip link）→地址/路由（ip addr/route）→DNS（resolvectl）→端口/防火墙（ss/nft）→抓包（tcpdump）→应用（curl/日志）顺序；"
        "ss -lntup 看监听，tcpdump 同时抓两端确认包是否到达，iperf3 测吞吐/丢包/重传，tc netem 模拟延迟/丢包验证重连；"
        "systemd-networkd 与 NetworkManager 避免同时管理同一接口，代理需同时处理 HTTP_PROXY/no_proxy 与 TLS 证书；容器/命名空间注意 veth、路由与 NAT 规则，生产防火墙默认拒绝只放行必要端口。",
    )
    return {"wifi": wifi, "ble": ble, "ethernet": eth, "thread": thread, "lorawan": lorawan,
            "mqtt": mqtt, "tls": tls, "network": network}


# ===================================================================== 9. 跨平台占位与组合
_CROSS_KEYS = {"esp32-cross", "stm32-cross", "rp2040-rp2350-cross", "nrf-cross",
               "cross-api", "cross-peripheral", "cross-pin", "cross-toolchain",
               "cross-error", "cross-wiring", "cross-porting"}


def _cross_placeholder(key, variant, meta, d):
    label = meta["label"]
    return {dom: B(
        f"{label} 的 {DOMAIN_CN[dom]} 跨平台对照在生成时展开为两个真实平台（A↔B），此占位记录不直接落盘。",
        ["平台 A 对照引脚", "平台 B 对照引脚", "平台 A 模组接口", "平台 B 模组接口"],
        ["平台 A 寄存器/接口", "平台 B 寄存器/接口", "平台 A 协议栈配置", "平台 B 协议栈配置"],
        ["平台 A API/命令", "平台 B API/命令", "平台 A 错误码", "平台 B 错误码"],
        ["平台 A 典型错误", "平台 B 典型错误", "平台 A 边界说明", "平台 B 边界说明"],
        f"{label} {DOMAIN_CN[dom]} 对照以两个真实平台组合生成；核验日期 2026-12-16。",
        ["echo cross-platform"]) for dom in DOMAINS}


@functools.lru_cache(maxsize=None)
def profile(key, variant=None):
    meta = SUB[key]
    flags = support_for(key, variant)
    if key in _CROSS_KEYS:
        return _cross_placeholder(key, variant, meta, flags)
    g = meta["group"]
    fn = {
        "esp32": _esp_build, "stm32": _stm32_build, "rp2040-rp2350": _rp_build,
        "nrf": _nrf_build, "avr": _avr_build, "mcs51": _mcs_build,
        "msp430": _msp_build, "linux-sbc": _linux_build,
    }.get(g)
    if fn is None:
        return _cross_placeholder(key, variant, meta, flags)
    out = fn(key, variant, meta, flags)
    assert set(out) == set(DOMAINS), (key, set(out) ^ set(DOMAINS))
    return out


def combine_dom(a_key, b_key):
    la, lb = SUB[a_key]["label"], SUB[b_key]["label"]
    A = profile(a_key, None)
    Bm = profile(b_key, None)
    out = {}
    for dom in DOMAINS:
        a, b = A[dom], Bm[dom]
        out[dom] = B(
            f"{la} ↔ {lb}：{a['inst']}；{lb}：{b['inst']}",
            [f"{la}：{x}" for x in a["pins"][:6]] + [f"{lb}：{x}" for x in b["pins"][:6]],
            [f"{la}：{x}" for x in a["regs"][:5]] + [f"{lb}：{x}" for x in b["regs"][:5]],
            [f"{la}：{x}" for x in a["apis"][:5]] + [f"{lb}：{x}" for x in b["apis"][:5]],
            [f"{la}：{x}" for x in a["errs"][:4]] + [f"{lb}：{x}" for x in b["errs"][:4]],
            f"{la}：{a['note']}；{lb}：{b['note']}",
            a["cmds"][:5] + b["cmds"][:5],
        )
    return out


if __name__ == "__main__":
    import json
    from collections import Counter
    c = Counter(); n = 0
    for k, m in SUB.items():
        for v in (m.get("variants") or [None]):
            p = profile(k, v)
            n += 1
            for d in DOMAINS:
                c[d] += 1
    print(json.dumps({"profiles": n, "domains": c}, ensure_ascii=False, indent=2))
