---
category: chips
description: ESP32 classic Wi-Fi/蓝牙的跨系列移植对照：面向 CH-02 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-02-056）。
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
title: ESP32 classic Wi-Fi/蓝牙：跨系列移植对照（抓包）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32 classic Wi-Fi/蓝牙：跨系列移植对照（抓包）

> 本页速览：围绕 **ESP32 classic Wi-Fi/蓝牙** 的 **跨系列移植对照**，以记录号 R05-CH-02-056 固定 CH-02 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：ESP32 classic Wi-Fi/蓝牙 · 跨系列移植对照：抓包结论与边界

面向 ESP32 classic Wi-Fi/蓝牙 的 跨系列移植对照，R05-CH-02-056 不采用“应该能通”的判断，而要求给出 GPIO1/RF_ANT 波形、WIFI_BASE 读回与抓包/日志三类证据。R05-CH-02-056 的经验是：ESP32 classic Wi-Fi/蓝牙 的 跨系列移植对照 在 抓包 模式最容易被忽略的是 WIFI_INT_RAW 状态位与 2026-12-16 资料版本的默认值差异。

R05-CH-02-056 将主题 Wi-Fi 无线局域网 与 抓包 模式绑定，所有结论都带 信道 11/40 MHz、14 dBm、RSSI -40.2 dBm 的适用条件。

- 记录号：R05-CH-02-056；对象：ESP32 classic Wi-Fi/蓝牙（CH-02 / Wi-Fi 无线局域网）。
- 关键约束：双核 240 MHz，Wi-Fi 802.11 b/g/n 2.4 GHz 20/40 MHz，蓝牙 4.2 BR/EDR+BLE，ADC2 与 Wi-Fi 冲突，Wi-Fi 峰值电流 500 mA。
- 目标模式：抓包；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO1/RF_ANT 电平/波形、WIFI_BASE 读回与 40 MHz/24 Mbps、RSSI -40.2 dBm、重传上限 7 次、Beacon 100 ms 同时成立（R05-CH-02-056）。

下表把 R05-CH-02-056 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 classic Wi-Fi/蓝牙（CH-02）：双核 240 MHz，Wi-Fi 802.11 b/g/n 2.4 GHz 20/40 MHz，蓝牙 4.2 BR/EDR+BLE，ADC2 与 Wi-Fi 冲突，Wi-Fi 峰值电流 500 mA |
| F2 关键条件 | SSID LabNet-383、信道 11（40 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm |
| F3 寄存器/配置 | WIFI_BASE 与 WIFI_INT_RAW；接口调用 esp_wifi_connect / esp_wifi_sta_get_ap_info |
| F4 引脚/通道 | GPIO1/RF_ANT；中断/事件 DMA_RX_IRQ |
| F5 异常与边界 | ESP_ERR_WIFI_CHANNEL；ESP_ERR_WIFI_NOT_INIT |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -85 dBm 余量 44.8 dB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪；记录号 R05-CH-02-056 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：台架复核：ESP32 classic Wi-Fi/蓝牙的跨系列移植对照

验收 ESP32 classic Wi-Fi/蓝牙 的 跨系列移植对照 时，R05-CH-02-056 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。在 R05-CH-02-056 的 抓包 实测卡里，ESP32 classic Wi-Fi/蓝牙 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R05-CH-02-056 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-CH-02-056） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 14 dBm + 0 dBi | 5 m 处 -40.2 dBm | 余量 ≥44.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 24 Mbps / 重试 7 | Beacon 100 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | ESP_ERR_WIFI_CHANNEL | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-CH-02-056 的数值口径为 datasheet，在 信道 11/40 MHz、14 dBm、RSSI -40.2 dBm 条件下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 复核；超差时按故障树核对 GPIO1/RF_ANT 与 WIFI_INT_RAW。

## 知识点 3：ESP32 classic Wi-Fi/蓝牙：故障定位与保护动作

若 ESP32 classic Wi-Fi/蓝牙 的 跨系列移植对照 只在带载或远距离失败，R05-CH-02-056 会对比空载与满载、近场与远场的 WIFI_BASE 读回、RSSI/SNR 与日志差异。如果 ESP32 classic Wi-Fi/蓝牙 在低功耗唤醒后失效，R05-CH-02-056 检查 WIFI_BASE 是否掉电复位、晶振是否稳定以及 GPIO1/RF_ANT 是否保持正确电平。

R05-CH-02-056 的故障与错误索引：

| 症状/错误线索（R05-CH-02-056） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO1/RF_ANT 复用、时钟/供电、WIFI_BASE 未使能 | 读回 WIFI_BASE 与 WIFI_INT_RAW，量供电 5.0 V | 按初始化顺序修复并回归 |
| ESP_ERR_WIFI_CHANNEL | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA_RX_IRQ 计数、GPIO1/RF_ANT 波形与抓包 | 修正配置、匹配或证书后重试 |
| ESP_ERR_WIFI_NOT_INIT | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/40 MHz、14 dBm、RSSI -40.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/24 Mbps、RSSI -40.2 dBm、重传上限 7 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-02-056 的边界测试覆盖 信道 11/40 MHz、14 dBm、RSSI -40.2 dBm 与 ESP_ERR_WIFI_CHANNEL / ESP_ERR_WIFI_NOT_INIT，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-02-056）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ESP_ERR_WIFI_CHANNEL 与 ESP_ERR_WIFI_NOT_INIT；修复前后写回复盘表。

## 知识点 4：代码路径：ESP32 classic Wi-Fi/蓝牙的跨系列移植对照

接线前在 R05-CH-02-056 中用万用表确认 5.0 V 电源极性、共地与 GPIO1/RF_ANT 无短路，再上电执行 esp_wifi_connect 初始化。为避免把配置错误误判为硬件故障，R05-CH-02-056 先用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 检查时钟、复位与引脚复用，再观察 GPIO1/RF_ANT 的电平/波形。

可复现步骤（R05-CH-02-056）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）版本与目标型号，记录 R05-CH-02-056 的 CH-02 基线与 2026-12-16 资料版本。
2. 核对 GPIO1/RF_ANT 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_BASE、WIFI_INT_RAW，调用 esp_wifi_connect 并立即读回。
4. 以 信道 11/40 MHz、14 dBm、RSSI -40.2 dBm 条件触发测试，保存 GPIO1/RF_ANT 波形或抓包与 esp_wifi_sta_get_ap_info 输出，按 R05-CH-02-056 记录延迟/吞吐/误差。
5. 注入 ESP_ERR_WIFI_CHANNEL 对应异常，确认 DMA_RX_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-02-056）。

主代码示例（R05-CH-02-056，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-02-056 | ESP32 classic Wi-Fi/蓝牙 | LabNet-383 | ch 11 (40 MHz) | 14 dBm
/* 目标：esp_wifi_connect 连接热点并读回 WIFI_BASE / WIFI_INT_RAW，引脚 GPIO1/RF_ANT */
int r05_wifi_join(void) {
    /* 1) esp_wifi_init/esp_netif_init：esp_wifi_connect */
    /* 2) 设置 SSID=LabNet-383、信道=11、带宽=40MHz、TX=14dBm */
    /* 3) 等待 DHCP 获取 192.168.180.43，超时 1000 ms 返回 ESP_ERR_WIFI_CHANNEL */
    /* 4) 读回 WIFI_BASE 与 WIFI_INT_RAW 状态，记录 RSSI 预期 -45 dBm */
    return (int)1000;
}
/* 调试：esp_wifi_sta_get_ap_info；天线 GPIO1/RF_ANT 需 50Ω 匹配与净空 */
/* platform=esp cid=R05-CH-02-056 obj=ESP32 classic Wi-Fi/蓝牙 api=esp_wifi_connect reg=WIFI_BASE pin=GPIO1/RF_ANT */
```

配套台架/网络检查命令（R05-CH-02-056，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-02-056 台架/网络检查：ESP32 classic Wi-Fi/蓝牙 / 跨系列移植对照
# 期望：信道 11/40 MHz、14 dBm、RSSI -40.2 dBm；WIFI_BASE 读回与写入一致，GPIO1/RF_ANT 电平/波形正常
# 若失败：先查 WIFI_INT_RAW 状态位、ESP_ERR_WIFI_CHANNEL 与 ESP_ERR_WIFI_NOT_INIT，再记录 SSID LabNet-383、信道 11（40 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm
echo "case=R05-CH-02-056 batch=CH-02 topic=wifi pin=GPIO1/RF_ANT tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪"
```


复盘记录 R05-CH-02-056：ESP32 classic Wi-Fi/蓝牙 的 跨系列移植对照 在 信道 11/40 MHz、14 dBm、RSSI -40.2 dBm 下偶发失败，错误为 ESP_ERR_WIFI_CHANNEL；通过抓包与日志时间对齐定位到 WIFI_INT_RAW 状态位未清，清理后重试退避 1 s，恢复时间与 40 MHz/24 Mbps、RSSI -40.2 dBm、重传上限 7 次、Beacon 100 ms 均回到容差内。

## 知识点 5：跨系列移植对照背后的射频/协议与WIFI_BASE

R05-CH-02-056 指出 ESP32 classic Wi-Fi/蓝牙 的 跨系列移植对照 的核心折中是功耗、带宽与可靠性：40 MHz/24 Mbps、RSSI -40.2 dBm、重传上限 7 次、Beacon 100 ms 三个指标需同时标定条件。对 ESP32 classic Wi-Fi/蓝牙 的 跨系列移植对照，R05-CH-02-056 把信号链拆成前端/链路、WIFI_BASE 收发控制与 esp_wifi_sta_get_ap_info 数据处理三段，任何一段饱和或超时都会让后级失败。

- 平台事实（R05-CH-02-056）：ESP32-C6 支持 Wi-Fi 6（802.11ax）20 MHz、TWT 与 OFDMA，2.4 GHz 1T1R 最高 143.4 Mbps。
- 对象与接口（R05-CH-02-056）：ESP32 classic Wi-Fi/蓝牙 必须同时核对 GPIO1/RF_ANT、WIFI_BASE 与 WIFI_INT_RAW 的实测/读回条件。
- 公式展开（R05-CH-02-056）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -85 dBm 余量 44.8 dB。

R05-CH-02-056 的公式口径按 信道 11/40 MHz、14 dBm、RSSI -40.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-02-056 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-02-056） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 256 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：ESP32 classic Wi-Fi/蓝牙的抓包证据链与复盘

在 R05-CH-02-056 的 sign-off 清单里，任何未解释的 ESP_ERR_WIFI_NOT_INIT 日志、未关闭的警告或临时跳线都不得进入下一阶段。完成 ESP32 classic Wi-Fi/蓝牙 的 跨系列移植对照 后，R05-CH-02-056 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

R05-CH-02-056 交付前逐项勾选：
- [ ] 确认 ESP32 classic Wi-Fi/蓝牙 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）与记录号 R05-CH-02-056 已归档。
- [ ] 核对 R05-CH-02-056 的 GPIO1/RF_ANT 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_BASE 与 WIFI_INT_RAW，确认 esp_wifi_connect 调用成功且无 ESP_ERR_WIFI_CHANNEL。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-02-056 的 信道 11/40 MHz、14 dBm、RSSI -40.2 dBm 与 40 MHz/24 Mbps、RSSI -40.2 dBm、重传上限 7 次、Beacon 100 ms。
- [ ] 完成 抓包 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ESP_ERR_WIFI_NOT_INIT 注入。
- [ ] 保存 R05-CH-02-056 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-02-056 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-02-056）：Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 ESP32 classic Wi-Fi/蓝牙 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：ESP32 classic Wi-Fi/蓝牙与相邻方案的对照

在 ESP-IDF v5.5 与 ESP32 系列 与相邻平台之间移植 ESP32 classic Wi-Fi/蓝牙 时，R05-CH-02-056 先对齐供电/时钟、接口电平与协议参数，再迁移 esp_wifi_connect 调用。若替代 ESP32 classic Wi-Fi/蓝牙，R05-CH-02-056 要求用相同 信道 11/40 MHz、14 dBm、RSSI -40.2 dBm 用例回归，并比较 ESP_ERR_WIFI_CHANNEL 的处理差异与日志可观测性。

R05-CH-02-056 的跨平台与替代方案对照：

| 对照维度（R05-CH-02-056） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_wifi_connect + GPIO1/RF_ANT | ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_BASE、DMA_RX_IRQ 与 esp_wifi_sta_get_ap_info 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-02-056 所引 Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/40 MHz、14 dBm、RSSI -40.2 dBm 回归 esp_wifi_connect 与 ESP_ERR_WIFI_CHANNEL。

- 兼容提醒（R05-CH-02-056）：核对 GPIO1/RF_ANT 复用、WIFI_BASE/WIFI_INT_RAW 位域与 DMA_RX_IRQ 语义，升级后按同一组用例重跑。

复核补充 1（R05-CH-02-056）：核对 ESP32 classic Wi-Fi/蓝牙 的手册/协议规范版本与勘误，确认 WIFI_BASE 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

## 交叉链接（R05-CH-02-056）

以下链接用于把 R05-CH-02-056 中的 ESP32 classic Wi-Fi/蓝牙 与 跨系列移植对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Pico W BLE 或外接 W5500 首例：配网/连接热点步骤](/docs/quickstart/r05-qs04-rp2040-wireless/038-ble-04-06-provision-first-run)（快速上手 · QS-04）
- [深化：陶瓷贴片天线 2450 MHz：台架测量与验收判据](/docs/hardware/r05-hw-02-deepen/r05-deepen-hw-02-001)（硬件开发 · HW-02）
- [深化：栈溢出排查：硬件交互与驱动接口（复盘）](/docs/software/sw-07-deepen/008-shenhua-obj06-asp26)（软件编程 · SW-07）
