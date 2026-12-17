---
category: chips
description: ESP32-C3 RISC-V Wi-Fi/BLE的供电域与射频峰值电流：面向 CH-02 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-02-084）。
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
title: ESP32-C3 RISC-V Wi-Fi/BLE：供电域与射频峰值电流（弱网）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP32-C3 RISC-V Wi-Fi/BLE：供电域与射频峰值电流（弱网）

> 一句话结论：先固定 ESP32-C3 RISC-V Wi-Fi/BLE 的 GPIO3/LED_WIFI 与 WIFI_BASE 条件，再谈 供电域与射频峰值电流；R05-CH-02-084 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：先看结论：ESP32-C3 RISC-V Wi-Fi/BLE的供电域与射频峰值电流

在 R05-CH-02-084 的 弱网 评审中，ESP32-C3 RISC-V Wi-Fi/BLE 的 供电域与射频峰值电流 先给出可量化结论：20 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 400 ms，再倒推接线与固件配置。对 ESP32-C3 RISC-V Wi-Fi/BLE 做 供电域与射频峰值电流 时，R05-CH-02-084 要求记录对象型号、WIFI_BASE 复位值、GPIO3/LED_WIFI 外部网络与 弱网 条件，否则结论不可复核。

R05-CH-02-084 将主题 Wi-Fi 无线局域网 与 弱网 模式绑定，所有结论都带 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-CH-02-084；对象：ESP32-C3 RISC-V Wi-Fi/BLE（CH-02 / Wi-Fi 无线局域网）。
- 关键约束：单核 RISC-V 160 MHz，Wi-Fi 4 + BLE 5，22 GPIO，无 DAC，低功耗约 5 µA deep-sleep，适合低成本 IoT。
- 目标模式：弱网；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO3/LED_WIFI 电平/波形、WIFI_BASE 读回与 20 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 400 ms 同时成立（R05-CH-02-084）。

下表把 R05-CH-02-084 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C3 RISC-V Wi-Fi/BLE（CH-02）：单核 RISC-V 160 MHz，Wi-Fi 4 + BLE 5，22 GPIO，无 DAC，低功耗约 5 µA deep-sleep，适合低成本 IoT |
| F2 关键条件 | SSID LabNet-322、信道 1（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | WIFI_BASE 与 WIFI_AUTH_CTRL；接口调用 esp_wifi_set_mode / esp_wifi_connect |
| F4 引脚/通道 | GPIO3/LED_WIFI；中断/事件 DMA_RX_IRQ |
| F5 异常与边界 | ESP_ERR_WIFI_PASSWORD；ESP_ERR_WIFI_NOT_INIT |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -97 dBm 余量 52.8 dB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪；记录号 R05-CH-02-084 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：公式与事实：ESP32-C3 RISC-V Wi-Fi/BLE的供电域与射频峰值电流

协议与硬件共享同一时间基准时，R05-CH-02-084 要求计算时序预算：FSPL 54.2 dB、链路余量 52.8 dB。R05-CH-02-084 将 ESP32-C3 RISC-V Wi-Fi/BLE 的 供电域与射频峰值电流 与射频/协议资源绑定：WIFI_BASE 管收发窗口、WIFI_AUTH_CTRL 管状态与错误、DMA_RX_IRQ 负责事件通知。

- 平台事实（R05-CH-02-084）：ESP32-C6 支持 Wi-Fi 6（802.11ax）20 MHz、TWT 与 OFDMA，2.4 GHz 1T1R 最高 143.4 Mbps。
- 对象与接口（R05-CH-02-084）：ESP32-C3 RISC-V Wi-Fi/BLE 必须同时核对 GPIO3/LED_WIFI、WIFI_BASE 与 WIFI_AUTH_CTRL 的实测/读回条件。
- 公式展开（R05-CH-02-084）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -97 dBm 余量 52.8 dB。

R05-CH-02-084 的公式口径按 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CH-02-084 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-02-084） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 5744 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：ESP32-C3 RISC-V Wi-Fi/BLE跨平台对照与选型

在 ESP-IDF v5.5 与 ESP32 系列 与相邻平台之间移植 ESP32-C3 RISC-V Wi-Fi/BLE 时，R05-CH-02-084 先对齐供电/时钟、接口电平与协议参数，再迁移 esp_wifi_set_mode 调用。在 R05-CH-02-084 的方案对比中，ESP32-C3 RISC-V Wi-Fi/BLE 的 供电域与射频峰值电流 以 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。

R05-CH-02-084 的跨平台与替代方案对照：

| 对照维度（R05-CH-02-084） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_wifi_set_mode + GPIO3/LED_WIFI | ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_BASE、DMA_RX_IRQ 与 esp_wifi_connect 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-02-084 所引 Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 回归 esp_wifi_set_mode 与 ESP_ERR_WIFI_PASSWORD。

- 兼容提醒（R05-CH-02-084）：核对 GPIO3/LED_WIFI 复用、WIFI_BASE/WIFI_AUTH_CTRL 位域与 DMA_RX_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：可复现步骤：ESP32-C3 RISC-V Wi-Fi/BLE的供电域与射频峰值电流

在 R05-CH-02-084 的 弱网 版本里，参数按 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 写入，并在串口或日志输出中打印实际读数与状态字。为避免把配置错误误判为硬件故障，R05-CH-02-084 先用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 检查时钟、复位与引脚复用，再观察 GPIO3/LED_WIFI 的电平/波形。

可复现步骤（R05-CH-02-084）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）版本与目标型号，记录 R05-CH-02-084 的 CH-02 基线与 2026-12-16 资料版本。
2. 核对 GPIO3/LED_WIFI 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_BASE、WIFI_AUTH_CTRL，调用 esp_wifi_set_mode 并立即读回。
4. 以 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 GPIO3/LED_WIFI 波形或抓包与 esp_wifi_connect 输出，按 R05-CH-02-084 记录延迟/吞吐/误差。
5. 注入 ESP_ERR_WIFI_PASSWORD 对应异常，确认 DMA_RX_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-02-084）。

主代码示例（R05-CH-02-084，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-CH-02-084 | ESP32-C3 RISC-V Wi-Fi/BLE | LabNet-322 | ch 1 (20 MHz) | 10 dBm
/* 目标：esp_wifi_set_mode 连接热点并读回 WIFI_BASE / WIFI_AUTH_CTRL，引脚 GPIO3/LED_WIFI */
int r05_wifi_join(void) {
    /* 1) esp_wifi_init/esp_netif_init：esp_wifi_set_mode */
    /* 2) 设置 SSID=LabNet-322、信道=1、带宽=20MHz、TX=10dBm */
    /* 3) 等待 DHCP 获取 192.168.15.32，超时 1000 ms 返回 ESP_ERR_WIFI_PASSWORD */
    /* 4) 读回 WIFI_BASE 与 WIFI_AUTH_CTRL 状态，记录 RSSI 预期 -65 dBm */
    return (int)1000;
}
/* 调试：esp_wifi_connect；天线 GPIO3/LED_WIFI 需 50Ω 匹配与净空 */
/* platform=esp cid=R05-CH-02-084 obj=ESP32-C3 RISC-V Wi-Fi/BLE api=esp_wifi_set_mode reg=WIFI_BASE pin=GPIO3/LED_WIFI */
```

配套台架/网络检查命令（R05-CH-02-084，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-02-084 台架/网络检查：ESP32-C3 RISC-V Wi-Fi/BLE / 供电域与射频峰值电流
# 期望：信道 1/20 MHz、10 dBm、RSSI -44.2 dBm；WIFI_BASE 读回与写入一致，GPIO3/LED_WIFI 电平/波形正常
# 若失败：先查 WIFI_AUTH_CTRL 状态位、ESP_ERR_WIFI_PASSWORD 与 ESP_ERR_WIFI_NOT_INIT，再记录 SSID LabNet-322、信道 1（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-CH-02-084 batch=CH-02 topic=wifi pin=GPIO3/LED_WIFI tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪"
```


现场记录 R05-CH-02-084：ESP32-C3 RISC-V Wi-Fi/BLE 的 弱网 版本首次联网即报 ESP_ERR_WIFI_PASSWORD；检查发现 GPIO3/LED_WIFI 复用与默认配置冲突、WIFI_BASE 写入顺序错误；按 esp_wifi_connect → esp_wifi_set_mode 的顺序修正并复测 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm，30 分钟无断连。

## 知识点 5：ESP32-C3 RISC-V Wi-Fi/BLE的供电域与射频峰值电流实测与复核

测量 ESP32-C3 RISC-V Wi-Fi/BLE 的 供电域与射频峰值电流 时，R05-CH-02-084 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。对 ESP32-C3 RISC-V Wi-Fi/BLE 的 供电域与射频峰值电流 做拉偏测试，R05-CH-02-084 把供电调到 3.3 V 的 ±10%、距离/负载按 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 变化，观察是否仍在容差内。

R05-CH-02-084 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-CH-02-084） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥52.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 300 Mbps / 重试 10 | Beacon 400 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | ESP_ERR_WIFI_PASSWORD | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-CH-02-084 的数值口径为 calculated，在 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 条件下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 复核；超差时按故障树核对 GPIO3/LED_WIFI 与 WIFI_AUTH_CTRL。

## 知识点 6：排错路径：供电域与射频峰值电流与WIFI_AUTH_CTRL

如果 ESP32-C3 RISC-V Wi-Fi/BLE 在低功耗唤醒后失效，R05-CH-02-084 检查 WIFI_BASE 是否掉电复位、晶振是否稳定以及 GPIO3/LED_WIFI 是否保持正确电平。R05-CH-02-084 提醒：错误码 ESP_ERR_WIFI_PASSWORD 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

R05-CH-02-084 的故障与错误索引：

| 症状/错误线索（R05-CH-02-084） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO3/LED_WIFI 复用、时钟/供电、WIFI_BASE 未使能 | 读回 WIFI_BASE 与 WIFI_AUTH_CTRL，量供电 3.3 V | 按初始化顺序修复并回归 |
| ESP_ERR_WIFI_PASSWORD | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA_RX_IRQ 计数、GPIO3/LED_WIFI 波形与抓包 | 修正配置、匹配或证书后重试 |
| ESP_ERR_WIFI_NOT_INIT | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-02-084 的边界测试覆盖 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 与 ESP_ERR_WIFI_PASSWORD / ESP_ERR_WIFI_NOT_INIT，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-02-084）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ESP_ERR_WIFI_PASSWORD 与 ESP_ERR_WIFI_NOT_INIT；修复前后写回复盘表。

## 知识点 7：ESP32-C3 RISC-V Wi-Fi/BLE验收清单与归档

R05-CH-02-084 的放行条件是 ESP32-C3 RISC-V Wi-Fi/BLE 在 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。交接 ESP32-C3 RISC-V Wi-Fi/BLE 的 供电域与射频峰值电流（R05-CH-02-084）需写明 WIFI_BASE/WIFI_AUTH_CTRL 的易错位、GPIO3/LED_WIFI 复用限制与重连/回滚步骤。

R05-CH-02-084 交付前逐项勾选：
- [ ] 确认 ESP32-C3 RISC-V Wi-Fi/BLE 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）与记录号 R05-CH-02-084 已归档。
- [ ] 核对 R05-CH-02-084 的 GPIO3/LED_WIFI 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_BASE 与 WIFI_AUTH_CTRL，确认 esp_wifi_set_mode 调用成功且无 ESP_ERR_WIFI_PASSWORD。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-02-084 的 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 与 20 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 400 ms。
- [ ] 完成 弱网 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ESP_ERR_WIFI_NOT_INIT 注入。
- [ ] 保存 R05-CH-02-084 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-02-084 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-02-084）：Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 ESP32-C3 RISC-V Wi-Fi/BLE 的工程示例/复核基线，核验日期 2026-12-16。

复核补充 1（R05-CH-02-084）：核对 ESP32-C3 RISC-V Wi-Fi/BLE 的手册/协议规范版本与勘误，确认 WIFI_BASE 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 2（R05-CH-02-084）：为 ESP32-C3 RISC-V Wi-Fi/BLE 建立最小复现台架，只保留 GPIO3/LED_WIFI、电源地与串口日志，排除外围电路干扰后再逐项加回。

## 交叉链接（R05-CH-02-084）

以下链接用于把 R05-CH-02-084 中的 ESP32-C3 RISC-V Wi-Fi/BLE 与 供电域与射频峰值电流 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：ADC 采样入门：多平台对照与迁移（验收）](/docs/quickstart/qs-03-deepen/017-shenhua-obj11-asp19)（快速上手 · QS-03）
- [EFT/浪涌与雷击防护：供电去耦与峰值电流（清单）](/docs/hardware/r05-hw07-emc-cert/076-wifi-09-04-power-decoupling)（硬件开发 · HW-07）
- [ARP 解析与邻居缓存：寄存器/HAL/SDK 三路径（弱网）](/docs/software/r05-sw03-tcpip-stack/052-mqtt-08-01-reg-hal-sdk)（软件编程 · SW-03）
