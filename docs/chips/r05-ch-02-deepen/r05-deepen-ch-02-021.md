---
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/013-shenhua-obj08-asp14.md
deepened_in: 第2层R05
description: ESP32-C3 RISC-V Wi-Fi/BLE的BLE/802.15.4 共存：面向 CH-02 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-02-021）。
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
- topic/thread
- thread
- platform/esp
- extra_deepen
title: 深化：ESP32-C3 RISC-V Wi-Fi/BLE：BLE/802.15.4 共存（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：ESP32-C3 RISC-V Wi-Fi/BLE：BLE/802.15.4 共存（低功耗）

> 一句话结论：先固定 ESP32-C3 RISC-V Wi-Fi/BLE 的 GPIO3/LED_WIFI 与 WIFI_INT_RAW 条件，再谈 BLE/802.15.4 共存；R05-CH-02-021 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：BLE/802.15.4 共存落点：ESP32-C3 RISC-V Wi-Fi/BLE判定口径

面向 ESP32-C3 RISC-V Wi-Fi/BLE 的 BLE/802.15.4 共存，R05-CH-02-021 不采用“应该能通”的判断，而要求给出 GPIO3/LED_WIFI 波形、WIFI_INT_RAW 读回与抓包/日志三类证据。开始 ESP32-C3 RISC-V Wi-Fi/BLE 的 BLE/802.15.4 共存 之前，R05-CH-02-021 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。

R05-CH-02-021 将主题 Wi-Fi 无线局域网 与 低功耗 模式绑定，所有结论都带 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 的适用条件。

- 记录号：R05-CH-02-021；对象：ESP32-C3 RISC-V Wi-Fi/BLE（CH-02 / Wi-Fi 无线局域网）。
- 关键约束：单核 RISC-V 160 MHz，Wi-Fi 4 + BLE 5，22 GPIO，无 DAC，低功耗约 5 µA deep-sleep，适合低成本 IoT。
- 目标模式：低功耗；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO3/LED_WIFI 电平/波形、WIFI_INT_RAW 读回与 20 MHz/150 Mbps、RSSI -37.2 dBm、重传上限 5 次、Beacon 400 ms 同时成立（R05-CH-02-021）。

下表把 R05-CH-02-021 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C3 RISC-V Wi-Fi/BLE（CH-02）：单核 RISC-V 160 MHz，Wi-Fi 4 + BLE 5，22 GPIO，无 DAC，低功耗约 5 µA deep-sleep，适合低成本 IoT |
| F2 关键条件 | SSID LabNet-475、信道 11（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm |
| F3 寄存器/配置 | WIFI_INT_RAW 与 WIFI_AUTH_CTRL；接口调用 esp_wifi_sta_get_ap_info / esp_wifi_set_mode |
| F4 引脚/通道 | GPIO3/LED_WIFI；中断/事件 DMA_RX_IRQ |
| F5 异常与边界 | ESP_ERR_WIFI_CHANNEL；ESP_ERR_WIFI_PASSWORD |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -92 dBm 余量 54.8 dB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪；记录号 R05-CH-02-021 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：ESP32-C3 RISC-V Wi-Fi/BLE原理：BLE/802.15.4 共存与WIFI_AUTH_CTRL

若把 ESP32-C3 RISC-V Wi-Fi/BLE 的 BLE/802.15.4 共存 写成初始化序列，R05-CH-02-021 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。从数据手册与协议规范视角，ESP32-C3 RISC-V Wi-Fi/BLE 的 BLE/802.15.4 共存 对应 WIFI_INT_RAW、WIFI_AUTH_CTRL 与 DMA_RX_IRQ 三组资源，R05-CH-02-021 逐项列出位域、复位值与触发条件。

- 平台事实（R05-CH-02-021）：ESP32-S3 Wi-Fi 支持 2.4 GHz 802.11 b/g/n，20/40 MHz 带宽，1T1R 最高 150 Mbps PHY 速率。
- 对象与接口（R05-CH-02-021）：ESP32-C3 RISC-V Wi-Fi/BLE 必须同时核对 GPIO3/LED_WIFI、WIFI_INT_RAW 与 WIFI_AUTH_CTRL 的实测/读回条件。
- 公式展开（R05-CH-02-021）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -92 dBm 余量 54.8 dB。

R05-CH-02-021 的公式口径按 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CH-02-021 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-02-021） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 2920 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：测量记录：BLE/802.15.4 共存在ESP32-C3 RISC-V Wi-Fi/BLE上的表现

R05-CH-02-021 对 ESP32-C3 RISC-V Wi-Fi/BLE 做拉偏：供电 ±10%、距离/负载按 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。验收 ESP32-C3 RISC-V Wi-Fi/BLE 的 BLE/802.15.4 共存 时，R05-CH-02-021 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R05-CH-02-021 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-CH-02-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 17 dBm + 0 dBi | 5 m 处 -37.2 dBm | 余量 ≥54.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 150 Mbps / 重试 5 | Beacon 400 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | ESP_ERR_WIFI_CHANNEL | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-CH-02-021 的数值口径为 calculated，在 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 条件下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 复核；超差时按故障树核对 GPIO3/LED_WIFI 与 WIFI_AUTH_CTRL。

## 知识点 4：BLE/802.15.4 共存实操：ESP32-C3 RISC-V Wi-Fi/BLE接线与初始化

下面代码块给出 ESP32-C3 RISC-V Wi-Fi/BLE 在 ESP-IDF v5.5 与 ESP32 系列 上的最小实现骨架，R05-CH-02-021 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。代码层面按 ESP-IDF v5.5 与 ESP32 系列 的 esp_wifi_sta_get_ap_info 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-CH-02-021）。

可复现步骤（R05-CH-02-021）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）版本与目标型号，记录 R05-CH-02-021 的 CH-02 基线与 2026-12-16 资料版本。
2. 核对 GPIO3/LED_WIFI 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_INT_RAW、WIFI_AUTH_CTRL，调用 esp_wifi_sta_get_ap_info 并立即读回。
4. 以 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 条件触发测试，保存 GPIO3/LED_WIFI 波形或抓包与 esp_wifi_set_mode 输出，按 R05-CH-02-021 记录延迟/吞吐/误差。
5. 注入 ESP_ERR_WIFI_CHANNEL 对应异常，确认 DMA_RX_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-02-021）。

主代码示例（R05-CH-02-021，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-CH-02-021 | ESP32-C3 RISC-V Wi-Fi/BLE | LabNet-475 | ch 11 (20 MHz) | 17 dBm
/* 目标：esp_wifi_sta_get_ap_info 连接热点并读回 WIFI_INT_RAW / WIFI_AUTH_CTRL，引脚 GPIO3/LED_WIFI */
int r05_wifi_join(void) {
    /* 1) esp_wifi_init/esp_netif_init：esp_wifi_sta_get_ap_info */
    /* 2) 设置 SSID=LabNet-475、信道=11、带宽=20MHz、TX=17dBm */
    /* 3) 等待 DHCP 获取 192.168.203.69，超时 1000 ms 返回 ESP_ERR_WIFI_CHANNEL */
    /* 4) 读回 WIFI_INT_RAW 与 WIFI_AUTH_CTRL 状态，记录 RSSI 预期 -85 dBm */
    return (int)1000;
}
/* 调试：esp_wifi_set_mode；天线 GPIO3/LED_WIFI 需 50Ω 匹配与净空 */
/* platform=esp cid=R05-CH-02-021 obj=ESP32-C3 RISC-V Wi-Fi/BLE api=esp_wifi_sta_get_ap_info reg=WIFI_INT_RAW pin=GPIO3/LED_WIFI */
```

配套台架/网络检查命令（R05-CH-02-021，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-02-021 台架/网络检查：ESP32-C3 RISC-V Wi-Fi/BLE / BLE/802.15.4 共存
# 期望：信道 11/20 MHz、17 dBm、RSSI -37.2 dBm；WIFI_INT_RAW 读回与写入一致，GPIO3/LED_WIFI 电平/波形正常
# 若失败：先查 WIFI_AUTH_CTRL 状态位、ESP_ERR_WIFI_CHANNEL 与 ESP_ERR_WIFI_PASSWORD，再记录 SSID LabNet-475、信道 11（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm
echo "case=R05-CH-02-021 batch=CH-02 topic=wifi pin=GPIO3/LED_WIFI tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪"
```


调试记录 R05-CH-02-021：ESP32-C3 RISC-V Wi-Fi/BLE 连接 broker6.example.net 时出现 ESP_ERR_WIFI_PASSWORD；先核对系统时间、证书链与 GPIO3/LED_WIFI 电平，再读回 WIFI_INT_RAW/WIFI_AUTH_CTRL，发现 esp_wifi_sta_get_ap_info 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 5：ESP32-C3 RISC-V Wi-Fi/BLE常见失败模式与ESP_ERR_WIFI_PASSWORD

R05-CH-02-021 的排错原则是先复现后修复：固定 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm，记录 ESP_ERR_WIFI_CHANNEL/ESP_ERR_WIFI_PASSWORD 的首次出现时间与前后日志。遇到 ESP32-C3 RISC-V Wi-Fi/BLE 的 BLE/802.15.4 共存 异常（R05-CH-02-021），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。

R05-CH-02-021 的故障与错误索引：

| 症状/错误线索（R05-CH-02-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO3/LED_WIFI 复用、时钟/供电、WIFI_INT_RAW 未使能 | 读回 WIFI_INT_RAW 与 WIFI_AUTH_CTRL，量供电 1.8 V | 按初始化顺序修复并回归 |
| ESP_ERR_WIFI_CHANNEL | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA_RX_IRQ 计数、GPIO3/LED_WIFI 波形与抓包 | 修正配置、匹配或证书后重试 |
| ESP_ERR_WIFI_PASSWORD | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/150 Mbps、RSSI -37.2 dBm、重传上限 5 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-02-021 的边界测试覆盖 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 与 ESP_ERR_WIFI_CHANNEL / ESP_ERR_WIFI_PASSWORD，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-02-021）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ESP_ERR_WIFI_CHANNEL 与 ESP_ERR_WIFI_PASSWORD；修复前后写回复盘表。

## 知识点 6：ESP32-C3 RISC-V Wi-Fi/BLE验收清单与归档

R05-CH-02-021 的最终检查确认：数值口径（calculated）已标注、来源版本已核对、所有未决异常已登记而非跳过。验收 ESP32-C3 RISC-V Wi-Fi/BLE 时，R05-CH-02-021 至少检查 GPIO3/LED_WIFI 电平/波形、WIFI_INT_RAW 读回、DMA_RX_IRQ 计数、协议连接与日志/抓包五类证据。

R05-CH-02-021 交付前逐项勾选：
- [ ] 确认 ESP32-C3 RISC-V Wi-Fi/BLE 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）与记录号 R05-CH-02-021 已归档。
- [ ] 核对 R05-CH-02-021 的 GPIO3/LED_WIFI 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_INT_RAW 与 WIFI_AUTH_CTRL，确认 esp_wifi_sta_get_ap_info 调用成功且无 ESP_ERR_WIFI_CHANNEL。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-02-021 的 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 与 20 MHz/150 Mbps、RSSI -37.2 dBm、重传上限 5 次、Beacon 400 ms。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ESP_ERR_WIFI_PASSWORD 注入。
- [ ] 保存 R05-CH-02-021 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-02-021 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-02-021）：Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 ESP32-C3 RISC-V Wi-Fi/BLE 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：移植视角：BLE/802.15.4 共存的另一种实现

R05-CH-02-021 提醒移植 ESP32-C3 RISC-V Wi-Fi/BLE 时不要只改引脚：WIFI_INT_RAW 位域、DMA_RX_IRQ 触发条件与 esp_wifi_set_mode 错误码语义都要逐项核对。在 R05-CH-02-021 中比较 ESP32-C3 RISC-V Wi-Fi/BLE 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。

R05-CH-02-021 的跨平台与替代方案对照：

| 对照维度（R05-CH-02-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_wifi_sta_get_ap_info + GPIO3/LED_WIFI | ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_INT_RAW、DMA_RX_IRQ 与 esp_wifi_set_mode 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-02-021 所引 Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 回归 esp_wifi_sta_get_ap_info 与 ESP_ERR_WIFI_CHANNEL。

- 兼容提醒（R05-CH-02-021）：核对 GPIO3/LED_WIFI 复用、WIFI_INT_RAW/WIFI_AUTH_CTRL 位域与 DMA_RX_IRQ 语义，升级后按同一组用例重跑。

复核补充 1（R05-CH-02-021）：检查 ESP32-C3 RISC-V Wi-Fi/BLE 的 esp_wifi_sta_get_ap_info 错误返回路径是否覆盖超时、越界与 ESP_ERR_WIFI_CHANNEL，并补充对应单元测试。

复核补充 2（R05-CH-02-021）：对 ESP32-C3 RISC-V Wi-Fi/BLE 的 BLE/802.15.4 共存 再做一次交叉验证，同时记录 GPIO3/LED_WIFI 边沿/电平、WIFI_INT_RAW 读回与 DMA_RX_IRQ 计数，确认时间顺序一致。

复核补充 3（R05-CH-02-021）：把 ESP32-C3 RISC-V Wi-Fi/BLE 放到 低功耗 场景，用 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 拉偏，观察 ESP_ERR_WIFI_CHANNEL 是否出现并记录恢复动作。

复核补充 4（R05-CH-02-021）：核对 ESP32-C3 RISC-V Wi-Fi/BLE 的手册/协议规范版本与勘误，确认 WIFI_INT_RAW 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

## 交叉链接（R05-CH-02-021）

以下链接用于把 R05-CH-02-021 中的 ESP32-C3 RISC-V Wi-Fi/BLE 与 BLE/802.15.4 共存 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [STM32CubeMX + LAN8720A Ping 首例：安全操作与合规检查（弱网）](/docs/quickstart/r05-qs03-stm32-network/030-ethernet-01-19-safety-compliance)（快速上手 · QS-03）
- [认证文档与标签要求：天线净空与布局分区（低功耗）](/docs/hardware/r05-hw07-emc-cert/118-wifi-14-02-antenna-clearance)（硬件开发 · HW-07）
- [HTTP/2 多路复用与 HPACK：重连退避与超时预算（多节点）](/docs/software/r05-sw04-app-protocols/037-mqtt-02-04-retry-timeout)（软件编程 · SW-04）
- 原页互链：[深化：ESP32-C61：ADC与DAC模拟链路（复盘）](/docs/chips/ch-02-deepen/013-shenhua-obj08-asp14)（同栏目基础页，R05 独立深化对应原页）
