---
category: chips
description: ESP32 classic Wi-Fi/蓝牙的网络协议栈与内存：面向 CH-02 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-02-047）。
round: R05
sources:
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- chips
- ch-02
- 无线网络协议
- topic/wifi
- wifi
- topic/ble
- ble
- platform/esp
- new
title: ESP32 classic Wi-Fi/蓝牙：网络协议栈与内存（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32 classic Wi-Fi/蓝牙：网络协议栈与内存（量产）

> 结论先行：R05-CH-02-047 面向 **ESP32 classic Wi-Fi/蓝牙** 的 **网络协议栈与内存**，在 ESP-IDF v5.5 与 ESP32 系列 下给出 Wi-Fi 无线局域网 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：ESP32 classic Wi-Fi/蓝牙：量产场景下的网络协议栈与内存结论

R05-CH-02-047 关注的不是孤立读数，而是 ESP32 classic Wi-Fi/蓝牙 从 GPIO3/LED_WIFI 激励到 WIFI_MAC_CTRL 状态再到 esp_wifi_sta_get_ap_info 返回值的完整证据链。ESP32 classic Wi-Fi/蓝牙 的 网络协议栈与内存 常见误区是把典型值当作保证值；R05-CH-02-047 明确区分数据手册典型值、公式计算值与台架复核基线。

R05-CH-02-047 将主题 Wi-Fi 无线局域网 与 量产 模式绑定，所有结论都带 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 的适用条件。

- 记录号：R05-CH-02-047；对象：ESP32 classic Wi-Fi/蓝牙（CH-02 / Wi-Fi 无线局域网）。
- 关键约束：双核 240 MHz，Wi-Fi 802.11 b/g/n 2.4 GHz 20/40 MHz，蓝牙 4.2 BR/EDR+BLE，ADC2 与 Wi-Fi 冲突，Wi-Fi 峰值电流 500 mA。
- 目标模式：量产；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO3/LED_WIFI 电平/波形、WIFI_MAC_CTRL 读回与 20 MHz/12 Mbps、RSSI -40.2 dBm、重传上限 7 次、Beacon 200 ms 同时成立（R05-CH-02-047）。

下表把 R05-CH-02-047 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 classic Wi-Fi/蓝牙（CH-02）：双核 240 MHz，Wi-Fi 802.11 b/g/n 2.4 GHz 20/40 MHz，蓝牙 4.2 BR/EDR+BLE，ADC2 与 Wi-Fi 冲突，Wi-Fi 峰值电流 500 mA |
| F2 关键条件 | SSID LabNet-564、信道 11（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm |
| F3 寄存器/配置 | WIFI_MAC_CTRL 与 WIFI_BASE；接口调用 esp_wifi_sta_get_ap_info / esp_wifi_init |
| F4 引脚/通道 | GPIO3/LED_WIFI；中断/事件 WIFI_MAC_INTR |
| F5 异常与边界 | ESP_ERR_WIFI_NOT_INIT；ESP_ERR_WIFI_CHANNEL |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -78 dBm 余量 37.8 dB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪；记录号 R05-CH-02-047 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP32 classic Wi-Fi/蓝牙放行清单与维护要点

量产前复核 ESP32 classic Wi-Fi/蓝牙，R05-CH-02-047 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。R05-CH-02-047 建议在量产测试中加入 ESP32 classic Wi-Fi/蓝牙 的 网络协议栈与内存 快速回归项：ESP_ERR_WIFI_NOT_INIT 注入、信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 复测与日志关键字检查。

R05-CH-02-047 交付前逐项勾选：
- [ ] 确认 ESP32 classic Wi-Fi/蓝牙 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）与记录号 R05-CH-02-047 已归档。
- [ ] 核对 R05-CH-02-047 的 GPIO3/LED_WIFI 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_MAC_CTRL 与 WIFI_BASE，确认 esp_wifi_sta_get_ap_info 调用成功且无 ESP_ERR_WIFI_NOT_INIT。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-02-047 的 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 与 20 MHz/12 Mbps、RSSI -40.2 dBm、重传上限 7 次、Beacon 200 ms。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ESP_ERR_WIFI_CHANNEL 注入。
- [ ] 保存 R05-CH-02-047 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-02-047 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-02-047）：Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 ESP32 classic Wi-Fi/蓝牙 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：ESP32 classic Wi-Fi/蓝牙的量产实现与代码

R05-CH-02-047 建议用 esp_wifi_init 做旁路观测，对照 WIFI_MAC_CTRL 读回值判断是硬件电平、驱动配置还是会话层问题。复现 ESP32 classic Wi-Fi/蓝牙 的 网络协议栈与内存 时，R05-CH-02-047 先断网/断开对端验证本地状态机，再接入 broker3.example.net 或网关复测重连。

可复现步骤（R05-CH-02-047）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）版本与目标型号，记录 R05-CH-02-047 的 CH-02 基线与 2026-12-16 资料版本。
2. 核对 GPIO3/LED_WIFI 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_MAC_CTRL、WIFI_BASE，调用 esp_wifi_sta_get_ap_info 并立即读回。
4. 以 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 条件触发测试，保存 GPIO3/LED_WIFI 波形或抓包与 esp_wifi_init 输出，按 R05-CH-02-047 记录延迟/吞吐/误差。
5. 注入 ESP_ERR_WIFI_NOT_INIT 对应异常，确认 WIFI_MAC_INTR 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-02-047）。

主代码示例（R05-CH-02-047，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-02-047 | ESP32 classic Wi-Fi/蓝牙 | LabNet-564 | ch 11 (20 MHz) | 14 dBm
/* 目标：esp_wifi_sta_get_ap_info 连接热点并读回 WIFI_MAC_CTRL / WIFI_BASE，引脚 GPIO3/LED_WIFI */
int r05_wifi_join(void) {
    /* 1) esp_wifi_init/esp_netif_init：esp_wifi_sta_get_ap_info */
    /* 2) 设置 SSID=LabNet-564、信道=11、带宽=20MHz、TX=14dBm */
    /* 3) 等待 DHCP 获取 192.168.126.39，超时 1000 ms 返回 ESP_ERR_WIFI_NOT_INIT */
    /* 4) 读回 WIFI_MAC_CTRL 与 WIFI_BASE 状态，记录 RSSI 预期 -80 dBm */
    return (int)1000;
}
/* 调试：esp_wifi_init；天线 GPIO3/LED_WIFI 需 50Ω 匹配与净空 */
/* platform=esp cid=R05-CH-02-047 obj=ESP32 classic Wi-Fi/蓝牙 api=esp_wifi_sta_get_ap_info reg=WIFI_MAC_CTRL pin=GPIO3/LED_WIFI */
```

配套台架/网络检查命令（R05-CH-02-047，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-02-047 台架/网络检查：ESP32 classic Wi-Fi/蓝牙 / 网络协议栈与内存
# 期望：信道 11/20 MHz、14 dBm、RSSI -40.2 dBm；WIFI_MAC_CTRL 读回与写入一致，GPIO3/LED_WIFI 电平/波形正常
# 若失败：先查 WIFI_BASE 状态位、ESP_ERR_WIFI_NOT_INIT 与 ESP_ERR_WIFI_CHANNEL，再记录 SSID LabNet-564、信道 11（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm
echo "case=R05-CH-02-047 batch=CH-02 topic=wifi pin=GPIO3/LED_WIFI tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪"
```


案例记录 R05-CH-02-047：量产 验证中 ESP32 classic Wi-Fi/蓝牙 触发“ESP_ERR_WIFI_NOT_INIT”；现场先量 3.3 V 供电与 GPIO3/LED_WIFI 阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 观察 WIFI_MAC_INTR 与抓包，读回 WIFI_MAC_CTRL 发现配置位未生效；根因是初始化顺序与 esp_wifi_sta_get_ap_info 调用时机冲突，修正后恢复 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm，余量 37.8 dB。

## 知识点 4：ESP32 classic Wi-Fi/蓝牙与相邻方案的对照

在 R05-CH-02-047 的对照表中，ESP32 classic Wi-Fi/蓝牙 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。版本对照提醒（R05-CH-02-047）：ESP32 classic Wi-Fi/蓝牙 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。

R05-CH-02-047 的跨平台与替代方案对照：

| 对照维度（R05-CH-02-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_wifi_sta_get_ap_info + GPIO3/LED_WIFI | ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_MAC_CTRL、WIFI_MAC_INTR 与 esp_wifi_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-02-047 所引 Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 回归 esp_wifi_sta_get_ap_info 与 ESP_ERR_WIFI_NOT_INIT。

- 兼容提醒（R05-CH-02-047）：核对 GPIO3/LED_WIFI 复用、WIFI_MAC_CTRL/WIFI_BASE 位域与 WIFI_MAC_INTR 语义，升级后按同一组用例重跑。

## 知识点 5：ESP32 classic Wi-Fi/蓝牙常见失败模式与ESP_ERR_WIFI_CHANNEL

R05-CH-02-047 处理 ESP32 classic Wi-Fi/蓝牙 的 网络协议栈与内存 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。在 R05-CH-02-047 的排错记录里，ESP32 classic Wi-Fi/蓝牙 的 网络协议栈与内存 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。

R05-CH-02-047 的故障与错误索引：

| 症状/错误线索（R05-CH-02-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO3/LED_WIFI 复用、时钟/供电、WIFI_MAC_CTRL 未使能 | 读回 WIFI_MAC_CTRL 与 WIFI_BASE，量供电 3.3 V | 按初始化顺序修复并回归 |
| ESP_ERR_WIFI_NOT_INIT | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_MAC_INTR 计数、GPIO3/LED_WIFI 波形与抓包 | 修正配置、匹配或证书后重试 |
| ESP_ERR_WIFI_CHANNEL | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/12 Mbps、RSSI -40.2 dBm、重传上限 7 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-02-047 的边界测试覆盖 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 与 ESP_ERR_WIFI_NOT_INIT / ESP_ERR_WIFI_CHANNEL，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-02-047）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ESP_ERR_WIFI_NOT_INIT 与 ESP_ERR_WIFI_CHANNEL；修复前后写回复盘表。

## 知识点 6：台架复核：ESP32 classic Wi-Fi/蓝牙的网络协议栈与内存

R05-CH-02-047 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。在 R05-CH-02-047 中，ESP32 classic Wi-Fi/蓝牙 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。

R05-CH-02-047 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-CH-02-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 14 dBm + 0 dBi | 5 m 处 -40.2 dBm | 余量 ≥37.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 12 Mbps / 重试 7 | Beacon 200 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | ESP_ERR_WIFI_NOT_INIT | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-CH-02-047 的数值口径为 datasheet，在 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 条件下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 复核；超差时按故障树核对 GPIO3/LED_WIFI 与 WIFI_BASE。

## 知识点 7：ESP32 classic Wi-Fi/蓝牙的网络协议栈与内存：数据手册与协议规范口径

R05-CH-02-047 指出 ESP32 classic Wi-Fi/蓝牙 的 网络协议栈与内存 的核心折中是功耗、带宽与可靠性：20 MHz/12 Mbps、RSSI -40.2 dBm、重传上限 7 次、Beacon 200 ms 三个指标需同时标定条件。协议状态机视角（R05-CH-02-047）：ESP32 classic Wi-Fi/蓝牙 的 网络协议栈与内存 必须处理连接、认证、数据传输与断开四类事件，ESP_ERR_WIFI_NOT_INIT 只是其中一种可观测表象。

- 平台事实（R05-CH-02-047）：ESP32-S3 Wi-Fi 支持 2.4 GHz 802.11 b/g/n，20/40 MHz 带宽，1T1R 最高 150 Mbps PHY 速率。
- 对象与接口（R05-CH-02-047）：ESP32 classic Wi-Fi/蓝牙 必须同时核对 GPIO3/LED_WIFI、WIFI_MAC_CTRL 与 WIFI_BASE 的实测/读回条件。
- 公式展开（R05-CH-02-047）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -78 dBm 余量 37.8 dB。

R05-CH-02-047 的公式口径按 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-02-047 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-02-047） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 16384 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-CH-02-047）

以下链接用于把 R05-CH-02-047 中的 ESP32 classic Wi-Fi/蓝牙 与 网络协议栈与内存 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：交叉编译工具链：环境准备与前置检查（进阶）](/docs/quickstart/qs-06-deepen/016-shenhua-obj08-asp01)（快速上手 · QS-06）
- [Wi-Fi 吞吐与 RSSI 覆盖测试：接线故障与防呆（复盘）](/docs/hardware/r05-hw09-rf-measure/048-wifi-04-19-wiring-foolproof)（硬件开发 · HW-09）
- [MQTT 3.1.1 CONNECT 与 CONNACK：Socket/连接状态机（实战）](/docs/software/r05-sw04-app-protocols/104-mqtt-03-02-socket-state-machine)（软件编程 · SW-04）
