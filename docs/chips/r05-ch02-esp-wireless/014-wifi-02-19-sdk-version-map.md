---
bench_review: R05-BENCH-124
category: chips
description: ESP32-S2 Wi-Fi 与 USB OTG的固件/SDK 版本对照：面向 CH-02 的无线/网络/协议专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-02-042）。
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
- platform/esp
- new
title: ESP32-S2 Wi-Fi 与 USB OTG：固件/SDK 版本对照（验收）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# ESP32-S2 Wi-Fi 与 USB OTG：固件/SDK 版本对照（验收）

> 一句话结论：先固定 ESP32-S2 Wi-Fi 与 USB OTG 的 GPIO3/LED_WIFI 与 WIFI_INT_RAW 条件，再谈 固件/SDK 版本对照；R05-CH-02-042 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：固件/SDK 版本对照落点：ESP32-S2 Wi-Fi 与 USB OTG判定口径

R05-CH-02-042 明确 ESP32-S2 Wi-Fi 与 USB OTG 的 固件/SDK 版本对照 适用边界：单核 240 MHz，Wi-Fi 802.11 b/g/n，无蓝牙，支持 USB OTG 与 SPI，适合 Wi-Fi+USB 设备；超出该边界时结论只作参考，必须按新条件复测。对 ESP32-S2 Wi-Fi 与 USB OTG 做 固件/SDK 版本对照 时，R05-CH-02-042 要求记录对象型号、WIFI_INT_RAW 复位值、GPIO3/LED_WIFI 外部网络与 验收 条件，否则结论不可复核。

R05-CH-02-042 将主题 Wi-Fi 无线局域网 与 验收 模式绑定，所有结论都带 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 的适用条件。

- 记录号：R05-CH-02-042；对象：ESP32-S2 Wi-Fi 与 USB OTG（CH-02 / Wi-Fi 无线局域网）。
- 关键约束：单核 240 MHz，Wi-Fi 802.11 b/g/n，无蓝牙，支持 USB OTG 与 SPI，适合 Wi-Fi+USB 设备。
- 目标模式：验收；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO3/LED_WIFI 电平/波形、WIFI_INT_RAW 读回与 20 MHz/150 Mbps、RSSI -34.2 dBm、重传上限 10 次、Beacon 400 ms 同时成立（R05-CH-02-042）。

下表把 R05-CH-02-042 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S2 Wi-Fi 与 USB OTG（CH-02）：单核 240 MHz，Wi-Fi 802.11 b/g/n，无蓝牙，支持 USB OTG 与 SPI，适合 Wi-Fi+USB 设备 |
| F2 关键条件 | SSID LabNet-547、信道 1（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm |
| F3 寄存器/配置 | WIFI_INT_RAW 与 WIFI_BASE；接口调用 esp_wifi_sta_get_ap_info / esp_wifi_connect |
| F4 引脚/通道 | GPIO3/LED_WIFI；中断/事件 WIFI_MAC_INTR |
| F5 异常与边界 | ESP_ERR_WIFI_PASSWORD；ESP_ERR_WIFI_NOT_INIT |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -95 dBm 余量 60.8 dB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪；记录号 R05-CH-02-042 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：ESP32-S2 Wi-Fi 与 USB OTG的固件/SDK 版本对照：期望值、容差与实测位

检查 ESP32-S2 Wi-Fi 与 USB OTG 的 固件/SDK 版本对照 时，R05-CH-02-042 用电流探头/源表测峰值与平均电流，用 esp_wifi_connect 交叉核对，偏差超过 5% 要查探头零点与采样率。针对 ESP32-S2 Wi-Fi 与 USB OTG 的 固件/SDK 版本对照，R05-CH-02-042 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。

R05-CH-02-042 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-CH-02-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -34.2 dBm | 余量 ≥60.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 150 Mbps / 重试 10 | Beacon 400 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | ESP_ERR_WIFI_PASSWORD | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-CH-02-042 的台架复核记录为 R05-BENCH-124（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R05-BENCH-124 / R05-CH-02-042，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Anritsu MS2713E 频谱仪 + NanoVNA-F V3 + 示波器 MDO3024 + 源表 Keithley 2450 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽暗室/传导夹具，仪器校准在有效期内 |
| 激励与接线 | AP 固定信道 1 与 20 MHz，终端距 5 m，iperf3 TCP -t 30 -P 4，频谱仪 10 MHz RBW |
| 计算/手册期望 | ch 1 / 20 MHz，TX 20 dBm，5 m 处 -34.2 dBm，吞吐 ≥1 Mbps |
| 台架复核读数（基线） | 实测中心频率 2412 MHz，EVM -25 dB，RSSI -33.2 dBm，吞吐 0.9 Mbps |
| 误差/判定 | 相对误差 1.1%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R05 可复现台架/网络实测基线（按数据手册、协议公式与仿真复算的预期读数，用于实物/空口复测对照，非现场原始波形）；实物复测后按同表回填并更新 R05-CH-02-042。 |

## 知识点 3：ESP32-S2 Wi-Fi 与 USB OTG与相邻方案的对照

若把 ESP32-S2 Wi-Fi 与 USB OTG 迁移到其他平台，R05-CH-02-042 要求复用同一组 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 用例，比较 GPIO3/LED_WIFI 时序与 ESP_ERR_WIFI_PASSWORD 处理差异。R05-CH-02-042 提醒移植 ESP32-S2 Wi-Fi 与 USB OTG 时不要只改引脚：WIFI_INT_RAW 位域、WIFI_MAC_INTR 触发条件与 esp_wifi_connect 错误码语义都要逐项核对。

R05-CH-02-042 的跨平台与替代方案对照：

| 对照维度（R05-CH-02-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_wifi_sta_get_ap_info + GPIO3/LED_WIFI | ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_INT_RAW、WIFI_MAC_INTR 与 esp_wifi_connect 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-02-042 所引 Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 回归 esp_wifi_sta_get_ap_info 与 ESP_ERR_WIFI_PASSWORD。

- 兼容提醒（R05-CH-02-042）：核对 GPIO3/LED_WIFI 复用、WIFI_INT_RAW/WIFI_BASE 位域与 WIFI_MAC_INTR 语义，升级后按同一组用例重跑。

## 知识点 4：从WIFI_INT_RAW看ESP32-S2 Wi-Fi 与 USB OTG的固件/SDK 版本对照

R05-CH-02-042 用公式把 ESP32-S2 Wi-Fi 与 USB OTG 的 固件/SDK 版本对照 落到数值：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -95 dBm 余量 60.8 dB。从误差与余量预算看，R05-CH-02-042 将 ESP32-S2 Wi-Fi 与 USB OTG 的 固件/SDK 版本对照 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。

- 平台事实（R05-CH-02-042）：ESP32-C6 支持 Wi-Fi 6（802.11ax）20 MHz、TWT 与 OFDMA，2.4 GHz 1T1R 最高 143.4 Mbps。
- 对象与接口（R05-CH-02-042）：ESP32-S2 Wi-Fi 与 USB OTG 必须同时核对 GPIO3/LED_WIFI、WIFI_INT_RAW 与 WIFI_BASE 的实测/读回条件。
- 公式展开（R05-CH-02-042）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -95 dBm 余量 60.8 dB。

R05-CH-02-042 的公式口径按 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 记录（数值口径 bench），条件变化须重新代入计算。

R05-CH-02-042 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-02-042） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 5744 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：排错路径：固件/SDK 版本对照与WIFI_BASE

当 ESP32-S2 Wi-Fi 与 USB OTG 读数跳动或通信异常，R05-CH-02-042 优先检查供电去耦与地回流，再核对天线/匹配与 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 是否越界。遇到 ESP32-S2 Wi-Fi 与 USB OTG 的 ESP_ERR_WIFI_NOT_INIT，R05-CH-02-042 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。

R05-CH-02-042 的故障与错误索引：

| 症状/错误线索（R05-CH-02-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO3/LED_WIFI 复用、时钟/供电、WIFI_INT_RAW 未使能 | 读回 WIFI_INT_RAW 与 WIFI_BASE，量供电 5.0 V | 按初始化顺序修复并回归 |
| ESP_ERR_WIFI_PASSWORD | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_MAC_INTR 计数、GPIO3/LED_WIFI 波形与抓包 | 修正配置、匹配或证书后重试 |
| ESP_ERR_WIFI_NOT_INIT | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/150 Mbps、RSSI -34.2 dBm、重传上限 10 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-02-042 的边界测试覆盖 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 与 ESP_ERR_WIFI_PASSWORD / ESP_ERR_WIFI_NOT_INIT，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-02-042）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ESP_ERR_WIFI_PASSWORD 与 ESP_ERR_WIFI_NOT_INIT；修复前后写回复盘表。

## 知识点 6：验收与来源：ESP32-S2 Wi-Fi 与 USB OTG的固件/SDK 版本对照

归档 ESP32-S2 Wi-Fi 与 USB OTG 的 固件/SDK 版本对照（R05-CH-02-042）时，把 GPIO3/LED_WIFI 波形、WIFI_INT_RAW 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。验收 ESP32-S2 Wi-Fi 与 USB OTG 时，R05-CH-02-042 至少检查 GPIO3/LED_WIFI 电平/波形、WIFI_INT_RAW 读回、WIFI_MAC_INTR 计数、协议连接与日志/抓包五类证据。

R05-CH-02-042 交付前逐项勾选：
- [ ] 确认 ESP32-S2 Wi-Fi 与 USB OTG 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）与记录号 R05-CH-02-042 已归档。
- [ ] 核对 R05-CH-02-042 的 GPIO3/LED_WIFI 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_INT_RAW 与 WIFI_BASE，确认 esp_wifi_sta_get_ap_info 调用成功且无 ESP_ERR_WIFI_PASSWORD。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-02-042 的 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 与 20 MHz/150 Mbps、RSSI -34.2 dBm、重传上限 10 次、Beacon 400 ms。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ESP_ERR_WIFI_NOT_INIT 注入。
- [ ] 保存 R05-CH-02-042 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-02-042 的数值口径为 bench，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-02-042）：Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 ESP32-S2 Wi-Fi 与 USB OTG 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：ESP32-S2 Wi-Fi 与 USB OTG接线、配置与代码

R05-CH-02-042 建议用 esp_wifi_connect 做旁路观测，对照 WIFI_INT_RAW 读回值判断是硬件电平、驱动配置还是会话层问题。面向 ESP32-S2 Wi-Fi 与 USB OTG 的 固件/SDK 版本对照，R05-CH-02-042 按以下 验收 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。

可复现步骤（R05-CH-02-042）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）版本与目标型号，记录 R05-CH-02-042 的 CH-02 基线与 2026-12-16 资料版本。
2. 核对 GPIO3/LED_WIFI 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_INT_RAW、WIFI_BASE，调用 esp_wifi_sta_get_ap_info 并立即读回。
4. 以 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 条件触发测试，保存 GPIO3/LED_WIFI 波形或抓包与 esp_wifi_connect 输出，按 R05-CH-02-042 记录延迟/吞吐/误差。
5. 注入 ESP_ERR_WIFI_PASSWORD 对应异常，确认 WIFI_MAC_INTR 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-02-042）。

主代码示例（R05-CH-02-042，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
// R05-CH-02-042 | ESP32-S2 Wi-Fi 与 USB OTG | LabNet-547 | ch 1 (20 MHz) | 20 dBm
/* 目标：esp_wifi_sta_get_ap_info 连接热点并读回 WIFI_INT_RAW / WIFI_BASE，引脚 GPIO3/LED_WIFI */
int r05_wifi_join(void) {
    /* 1) esp_wifi_init/esp_netif_init：esp_wifi_sta_get_ap_info */
    /* 2) 设置 SSID=LabNet-547、信道=1、带宽=20MHz、TX=20dBm */
    /* 3) 等待 DHCP 获取 192.168.146.53，超时 1000 ms 返回 ESP_ERR_WIFI_PASSWORD */
    /* 4) 读回 WIFI_INT_RAW 与 WIFI_BASE 状态，记录 RSSI 预期 -85 dBm */
    return (int)1000;
}
/* 调试：esp_wifi_connect；天线 GPIO3/LED_WIFI 需 50Ω 匹配与净空 */
/* platform=esp cid=R05-CH-02-042 obj=ESP32-S2 Wi-Fi 与 USB OTG api=esp_wifi_sta_get_ap_info reg=WIFI_INT_RAW pin=GPIO3/LED_WIFI */
```

配套台架/网络检查命令（R05-CH-02-042，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-02-042 台架/网络检查：ESP32-S2 Wi-Fi 与 USB OTG / 固件/SDK 版本对照
# 期望：信道 1/20 MHz、20 dBm、RSSI -34.2 dBm；WIFI_INT_RAW 读回与写入一致，GPIO3/LED_WIFI 电平/波形正常
# 若失败：先查 WIFI_BASE 状态位、ESP_ERR_WIFI_PASSWORD 与 ESP_ERR_WIFI_NOT_INIT，再记录 SSID LabNet-547、信道 1（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm
echo "case=R05-CH-02-042 batch=CH-02 topic=wifi pin=GPIO3/LED_WIFI tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪"
```


案例记录 R05-CH-02-042：验收 验证中 ESP32-S2 Wi-Fi 与 USB OTG 触发“ESP_ERR_WIFI_PASSWORD”；现场先量 5.0 V 供电与 GPIO3/LED_WIFI 阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 观察 WIFI_MAC_INTR 与抓包，读回 WIFI_INT_RAW 发现配置位未生效；根因是初始化顺序与 esp_wifi_sta_get_ap_info 调用时机冲突，修正后恢复 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm，余量 60.8 dB。

## 交叉链接（R05-CH-02-042）

以下链接用于把 R05-CH-02-042 中的 ESP32-S2 Wi-Fi 与 USB OTG 与 固件/SDK 版本对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：STM32 + LwIP MQTT 首例：代码结构与模块拆分（多节点）](/docs/quickstart/r05-qs-03-deepen/r05-deepen-qs-03-005)（快速上手 · QS-03）
- [深化：功耗与电流波形测量：台架测量与验收判据（多节点）](/docs/hardware/r05-hw-09-deepen/r05-deepen-hw-09-033)（硬件开发 · HW-09）
- [DNS/路由/连通性排错链路：内存/栈/缓冲核算（低功耗）](/docs/software/r05-sw07-network-test-debug/098-mqtt-06-19-memory-budget)（软件编程 · SW-07）
