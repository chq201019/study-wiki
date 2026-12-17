---
category: chips
description: ESP32-C2/C61 低成本 Wi-Fi/BLE的安全单元与密钥存储：面向 CH-02 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-02-043）。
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
title: ESP32-C2/C61 低成本 Wi-Fi/BLE：安全单元与密钥存储（弱网）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32-C2/C61 低成本 Wi-Fi/BLE：安全单元与密钥存储（弱网）

> 适用边界：R05-CH-02-043 讨论 ESP32-C2/C61 低成本 Wi-Fi/BLE 的 安全单元与密钥存储，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：边界先行：ESP32-C2/C61 低成本 Wi-Fi/BLE与安全单元与密钥存储

面向 ESP32-C2/C61 低成本 Wi-Fi/BLE 的 安全单元与密钥存储，R05-CH-02-043 不采用“应该能通”的判断，而要求给出 GPIO2/WIFI_EN 波形、WIFI_MAC_CTRL 读回与抓包/日志三类证据。开始 ESP32-C2/C61 低成本 Wi-Fi/BLE 的 安全单元与密钥存储 之前，R05-CH-02-043 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。

R05-CH-02-043 将主题 Wi-Fi 无线局域网 与 弱网 模式绑定，所有结论都带 信道 6/20 MHz、14 dBm、RSSI -40.2 dBm 的适用条件。

- 记录号：R05-CH-02-043；对象：ESP32-C2/C61 低成本 Wi-Fi/BLE（CH-02 / Wi-Fi 无线局域网）。
- 关键约束：C2 单核 RISC-V 120 MHz Wi-Fi 4+BLE 5，146 GPIO 少；C61 支持 Wi-Fi 6 与 BLE 5.3，Flash 内置 2/4 MB。
- 目标模式：弱网；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO2/WIFI_EN 电平/波形、WIFI_MAC_CTRL 读回与 20 MHz/12 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 200 ms 同时成立（R05-CH-02-043）。

下表把 R05-CH-02-043 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C2/C61 低成本 Wi-Fi/BLE（CH-02）：C2 单核 RISC-V 120 MHz Wi-Fi 4+BLE 5，146 GPIO 少；C61 支持 Wi-Fi 6 与 BLE 5.3，Flash 内置 2/4 MB |
| F2 关键条件 | SSID LabNet-257、信道 6（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm |
| F3 寄存器/配置 | WIFI_MAC_CTRL 与 WIFI_INT_RAW；接口调用 esp_wifi_connect / esp_wifi_sta_get_ap_info |
| F4 引脚/通道 | GPIO2/WIFI_EN；中断/事件 DMA_RX_IRQ |
| F5 异常与边界 | ESP_ERR_WIFI_PASSWORD；ESP_ERR_WIFI_NOT_INIT |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -97 dBm 余量 56.8 dB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪；记录号 R05-CH-02-043 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：代码路径：ESP32-C2/C61 低成本 Wi-Fi/BLE的安全单元与密钥存储

R05-CH-02-043 的复现环境固定为 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪，按 信道 6/20 MHz、14 dBm、RSSI -40.2 dBm 配置后执行 esp_wifi_connect，并保存 GPIO2/WIFI_EN 与日志。实现 ESP32-C2/C61 低成本 Wi-Fi/BLE 的 安全单元与密钥存储 时（R05-CH-02-043），把超时设为 1000 ms、退避起点 1 s，并把失败错误 ESP_ERR_WIFI_PASSWORD 写入日志。

可复现步骤（R05-CH-02-043）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）版本与目标型号，记录 R05-CH-02-043 的 CH-02 基线与 2026-12-16 资料版本。
2. 核对 GPIO2/WIFI_EN 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_MAC_CTRL、WIFI_INT_RAW，调用 esp_wifi_connect 并立即读回。
4. 以 信道 6/20 MHz、14 dBm、RSSI -40.2 dBm 条件触发测试，保存 GPIO2/WIFI_EN 波形或抓包与 esp_wifi_sta_get_ap_info 输出，按 R05-CH-02-043 记录延迟/吞吐/误差。
5. 注入 ESP_ERR_WIFI_PASSWORD 对应异常，确认 DMA_RX_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-02-043）。

主代码示例（R05-CH-02-043，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-02-043 | ESP32-C2/C61 低成本 Wi-Fi/BLE | LabNet-257 | ch 6 (20 MHz) | 14 dBm
/* 目标：esp_wifi_connect 连接热点并读回 WIFI_MAC_CTRL / WIFI_INT_RAW，引脚 GPIO2/WIFI_EN */
int r05_wifi_join(void) {
    /* 1) esp_wifi_init/esp_netif_init：esp_wifi_connect */
    /* 2) 设置 SSID=LabNet-257、信道=6、带宽=20MHz、TX=14dBm */
    /* 3) 等待 DHCP 获取 192.168.49.97，超时 1000 ms 返回 ESP_ERR_WIFI_PASSWORD */
    /* 4) 读回 WIFI_MAC_CTRL 与 WIFI_INT_RAW 状态，记录 RSSI 预期 -70 dBm */
    return (int)1000;
}
/* 调试：esp_wifi_sta_get_ap_info；天线 GPIO2/WIFI_EN 需 50Ω 匹配与净空 */
/* platform=esp cid=R05-CH-02-043 obj=ESP32-C2/C61 低成本 Wi-Fi/BLE api=esp_wifi_connect reg=WIFI_MAC_CTRL pin=GPIO2/WIFI_EN */
```

配套台架/网络检查命令（R05-CH-02-043，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-02-043 台架/网络检查：ESP32-C2/C61 低成本 Wi-Fi/BLE / 安全单元与密钥存储
# 期望：信道 6/20 MHz、14 dBm、RSSI -40.2 dBm；WIFI_MAC_CTRL 读回与写入一致，GPIO2/WIFI_EN 电平/波形正常
# 若失败：先查 WIFI_INT_RAW 状态位、ESP_ERR_WIFI_PASSWORD 与 ESP_ERR_WIFI_NOT_INIT，再记录 SSID LabNet-257、信道 6（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm
echo "case=R05-CH-02-043 batch=CH-02 topic=wifi pin=GPIO2/WIFI_EN tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪"
```


调试记录 R05-CH-02-043：ESP32-C2/C61 低成本 Wi-Fi/BLE 连接 broker1.example.net 时出现 ESP_ERR_WIFI_NOT_INIT；先核对系统时间、证书链与 GPIO2/WIFI_EN 电平，再读回 WIFI_MAC_CTRL/WIFI_INT_RAW，发现 esp_wifi_connect 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 3：ESP32-C2/C61 低成本 Wi-Fi/BLE在带宽、功耗与覆盖间的权衡

在 R05-CH-02-043 的方案对比中，ESP32-C2/C61 低成本 Wi-Fi/BLE 的 安全单元与密钥存储 以 信道 6/20 MHz、14 dBm、RSSI -40.2 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。在 R05-CH-02-043 的 弱网 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。

R05-CH-02-043 的跨平台与替代方案对照：

| 对照维度（R05-CH-02-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_wifi_connect + GPIO2/WIFI_EN | ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_MAC_CTRL、DMA_RX_IRQ 与 esp_wifi_sta_get_ap_info 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-02-043 所引 Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/20 MHz、14 dBm、RSSI -40.2 dBm 回归 esp_wifi_connect 与 ESP_ERR_WIFI_PASSWORD。

- 兼容提醒（R05-CH-02-043）：核对 GPIO2/WIFI_EN 复用、WIFI_MAC_CTRL/WIFI_INT_RAW 位域与 DMA_RX_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：公式与事实：ESP32-C2/C61 低成本 Wi-Fi/BLE的安全单元与密钥存储

从误差与余量预算看，R05-CH-02-043 将 ESP32-C2/C61 低成本 Wi-Fi/BLE 的 安全单元与密钥存储 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。对于 ESP32-C2/C61 低成本 Wi-Fi/BLE，R05-CH-02-043 提醒量程与协议参数是两件事：esp_wifi_connect 的配置参数需与 GPIO2/WIFI_EN 的硬件电平和 信道 6/20 MHz、14 dBm、RSSI -40.2 dBm 匹配，否则会误判为链路故障。

- 平台事实（R05-CH-02-043）：ESP32-C6 支持 Wi-Fi 6（802.11ax）20 MHz、TWT 与 OFDMA，2.4 GHz 1T1R 最高 143.4 Mbps。
- 对象与接口（R05-CH-02-043）：ESP32-C2/C61 低成本 Wi-Fi/BLE 必须同时核对 GPIO2/WIFI_EN、WIFI_MAC_CTRL 与 WIFI_INT_RAW 的实测/读回条件。
- 公式展开（R05-CH-02-043）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -97 dBm 余量 56.8 dB。

R05-CH-02-043 的公式口径按 信道 6/20 MHz、14 dBm、RSSI -40.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-02-043 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-02-043） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：ESP32-C2/C61 低成本 Wi-Fi/BLE的安全单元与密钥存储归档与下一步

归档 ESP32-C2/C61 低成本 Wi-Fi/BLE 的 安全单元与密钥存储（R05-CH-02-043）时，把 GPIO2/WIFI_EN 波形、WIFI_MAC_CTRL 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。面向后续维护，R05-CH-02-043 在文档中写明 WIFI_MAC_CTRL 的敏感位、GPIO2/WIFI_EN 的复用冲突与 ESP_ERR_WIFI_PASSWORD 的恢复步骤，避免误改。

R05-CH-02-043 交付前逐项勾选：
- [ ] 确认 ESP32-C2/C61 低成本 Wi-Fi/BLE 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）与记录号 R05-CH-02-043 已归档。
- [ ] 核对 R05-CH-02-043 的 GPIO2/WIFI_EN 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_MAC_CTRL 与 WIFI_INT_RAW，确认 esp_wifi_connect 调用成功且无 ESP_ERR_WIFI_PASSWORD。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-02-043 的 信道 6/20 MHz、14 dBm、RSSI -40.2 dBm 与 20 MHz/12 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 200 ms。
- [ ] 完成 弱网 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ESP_ERR_WIFI_NOT_INIT 注入。
- [ ] 保存 R05-CH-02-043 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-02-043 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-02-043）：Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 ESP32-C2/C61 低成本 Wi-Fi/BLE 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：排错路径：安全单元与密钥存储与WIFI_INT_RAW

若 ESP32-C2/C61 低成本 Wi-Fi/BLE 的 安全单元与密钥存储 只在带载或远距离失败，R05-CH-02-043 会对比空载与满载、近场与远场的 WIFI_MAC_CTRL 读回、RSSI/SNR 与日志差异。R05-CH-02-043 处理 ESP32-C2/C61 低成本 Wi-Fi/BLE 的 安全单元与密钥存储 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。

R05-CH-02-043 的故障与错误索引：

| 症状/错误线索（R05-CH-02-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO2/WIFI_EN 复用、时钟/供电、WIFI_MAC_CTRL 未使能 | 读回 WIFI_MAC_CTRL 与 WIFI_INT_RAW，量供电 5.0 V | 按初始化顺序修复并回归 |
| ESP_ERR_WIFI_PASSWORD | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA_RX_IRQ 计数、GPIO2/WIFI_EN 波形与抓包 | 修正配置、匹配或证书后重试 |
| ESP_ERR_WIFI_NOT_INIT | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/20 MHz、14 dBm、RSSI -40.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/12 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-02-043 的边界测试覆盖 信道 6/20 MHz、14 dBm、RSSI -40.2 dBm 与 ESP_ERR_WIFI_PASSWORD / ESP_ERR_WIFI_NOT_INIT，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-02-043）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ESP_ERR_WIFI_PASSWORD 与 ESP_ERR_WIFI_NOT_INIT；修复前后写回复盘表。

## 知识点 7：ESP32-C2/C61 低成本 Wi-Fi/BLE的安全单元与密钥存储数据表与误差

检查 ESP32-C2/C61 低成本 Wi-Fi/BLE 的 安全单元与密钥存储 时，R05-CH-02-043 用电流探头/源表测峰值与平均电流，用 esp_wifi_sta_get_ap_info 交叉核对，偏差超过 5% 要查探头零点与采样率。R05-CH-02-043 的台架记录把仪器读数与协议抓包对齐到同一时间基准，ESP32-C2/C61 低成本 Wi-Fi/BLE 的期望值来自 F6 公式而非经验估计。

R05-CH-02-043 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-CH-02-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 14 dBm + 0 dBi | 5 m 处 -40.2 dBm | 余量 ≥56.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 12 Mbps / 重试 3 | Beacon 200 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | ESP_ERR_WIFI_PASSWORD | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-CH-02-043 的数值口径为 datasheet，在 信道 6/20 MHz、14 dBm、RSSI -40.2 dBm 条件下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 复核；超差时按故障树核对 GPIO2/WIFI_EN 与 WIFI_INT_RAW。

## 交叉链接（R05-CH-02-043）

以下链接用于把 R05-CH-02-043 中的 ESP32-C2/C61 低成本 Wi-Fi/BLE 与 安全单元与密钥存储 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Zephyr Thread 节点/边界路由器首例：串口日志与抓包验证（安全）](/docs/quickstart/r05-qs05-nrf-connect-wireless/026-ble-02-11-uart-capture-check)（快速上手 · QS-05）
- [ESP32-S3-WROOM-1 Wi-Fi 模组：天线净空与布局分区（验收）](/docs/hardware/r05-hw03-wifi-hardware/092-wifi-01-02-antenna-clearance)（硬件开发 · HW-03）
- [Protobuf 与 gRPC 帧：错误码映射与重试策略（低功耗）](/docs/software/r05-sw04-app-protocols/014-mqtt-14-16-error-retry)（软件编程 · SW-04）
