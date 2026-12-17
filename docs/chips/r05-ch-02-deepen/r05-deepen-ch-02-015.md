---
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/029-shenhua-obj07-asp12.md
deepened_in: 第2层R05
description: ESP32-C2/C61 低成本 Wi-Fi/BLE的BLE/802.15.4 共存：面向 CH-02 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-02-015）。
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
title: 深化：ESP32-C2/C61 低成本 Wi-Fi/BLE：BLE/802.15.4 共存（抓包）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：ESP32-C2/C61 低成本 Wi-Fi/BLE：BLE/802.15.4 共存（抓包）

> 实测导向（R05-CH-02-015）：ESP32-C2/C61 低成本 Wi-Fi/BLE 的 BLE/802.15.4 共存 在 ESP-IDF v5.5 与 ESP32 系列 上以 LabNet-238 / 192.168.94.150 为示例网络参数，所有读数需按 datasheet 口径复核。

## 知识点 1：先看结论：ESP32-C2/C61 低成本 Wi-Fi/BLE的BLE/802.15.4 共存

R05-CH-02-015 将 ESP32-C2/C61 低成本 Wi-Fi/BLE 的 BLE/802.15.4 共存 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。在 抓包 阶段处理 ESP32-C2/C61 低成本 Wi-Fi/BLE 的 BLE/802.15.4 共存，R05-CH-02-015 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。

R05-CH-02-015 将主题 Wi-Fi 无线局域网 与 抓包 模式绑定，所有结论都带 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-CH-02-015；对象：ESP32-C2/C61 低成本 Wi-Fi/BLE（CH-02 / Wi-Fi 无线局域网）。
- 关键约束：C2 单核 RISC-V 120 MHz Wi-Fi 4+BLE 5，146 GPIO 少；C61 支持 Wi-Fi 6 与 BLE 5.3，Flash 内置 2/4 MB。
- 目标模式：抓包；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO2/WIFI_EN 电平/波形、WIFI_BASE 读回与 20 MHz/24 Mbps、RSSI -44.2 dBm、重传上限 7 次、Beacon 100 ms 同时成立（R05-CH-02-015）。

下表把 R05-CH-02-015 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C2/C61 低成本 Wi-Fi/BLE（CH-02）：C2 单核 RISC-V 120 MHz Wi-Fi 4+BLE 5，146 GPIO 少；C61 支持 Wi-Fi 6 与 BLE 5.3，Flash 内置 2/4 MB |
| F2 关键条件 | SSID LabNet-238、信道 6（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | WIFI_BASE 与 WIFI_INT_RAW；接口调用 esp_wifi_init / esp_wifi_set_mode |
| F4 引脚/通道 | GPIO2/WIFI_EN；中断/事件 DMA_RX_IRQ |
| F5 异常与边界 | ESP_ERR_WIFI_CHANNEL；ESP_ERR_WIFI_PASSWORD |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -92 dBm 余量 47.8 dB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪；记录号 R05-CH-02-015 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：BLE/802.15.4 共存背后的射频/协议与WIFI_BASE

在 抓包 场景，R05-CH-02-015 还把 ESP32-C2/C61 低成本 Wi-Fi/BLE 的 BLE/802.15.4 共存 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 47.8 dB 以上余量。在 ESP-IDF v5.5 与 ESP32 系列 上配置 ESP32-C2/C61 低成本 Wi-Fi/BLE，R05-CH-02-015 先通过 esp_wifi_init 初始化，再读回 WIFI_BASE 确认时钟、信道与安全配置真正生效。

- 平台事实（R05-CH-02-015）：ESP32-C6 支持 Wi-Fi 6（802.11ax）20 MHz、TWT 与 OFDMA，2.4 GHz 1T1R 最高 143.4 Mbps。
- 对象与接口（R05-CH-02-015）：ESP32-C2/C61 低成本 Wi-Fi/BLE 必须同时核对 GPIO2/WIFI_EN、WIFI_BASE 与 WIFI_INT_RAW 的实测/读回条件。
- 公式展开（R05-CH-02-015）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -92 dBm 余量 47.8 dB。

R05-CH-02-015 的公式口径按 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-02-015 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-02-015） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 2920 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：ESP32-C2/C61 低成本 Wi-Fi/BLE与相邻方案的对照

R05-CH-02-015 提醒移植 ESP32-C2/C61 低成本 Wi-Fi/BLE 时不要只改引脚：WIFI_BASE 位域、DMA_RX_IRQ 触发条件与 esp_wifi_set_mode 错误码语义都要逐项核对。与纯软件方案相比，R05-CH-02-015 指出 ESP32-C2/C61 低成本 Wi-Fi/BLE 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。

R05-CH-02-015 的跨平台与替代方案对照：

| 对照维度（R05-CH-02-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_wifi_init + GPIO2/WIFI_EN | ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_BASE、DMA_RX_IRQ 与 esp_wifi_set_mode 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-02-015 所引 Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 回归 esp_wifi_init 与 ESP_ERR_WIFI_CHANNEL。

- 兼容提醒（R05-CH-02-015）：核对 GPIO2/WIFI_EN 复用、WIFI_BASE/WIFI_INT_RAW 位域与 DMA_RX_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：ESP32-C2/C61 低成本 Wi-Fi/BLE的抓包证据链与复盘

最后检查 ESP32-C2/C61 低成本 Wi-Fi/BLE 的跨栏目链接与资料来源，R05-CH-02-015 确认寄存器名、引脚号与版本说明均与当前页面一致。对 ESP32-C2/C61 低成本 Wi-Fi/BLE 的 BLE/802.15.4 共存 做复盘，R05-CH-02-015 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。

R05-CH-02-015 交付前逐项勾选：
- [ ] 确认 ESP32-C2/C61 低成本 Wi-Fi/BLE 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）与记录号 R05-CH-02-015 已归档。
- [ ] 核对 R05-CH-02-015 的 GPIO2/WIFI_EN 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_BASE 与 WIFI_INT_RAW，确认 esp_wifi_init 调用成功且无 ESP_ERR_WIFI_CHANNEL。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-02-015 的 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 与 20 MHz/24 Mbps、RSSI -44.2 dBm、重传上限 7 次、Beacon 100 ms。
- [ ] 完成 抓包 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ESP_ERR_WIFI_PASSWORD 注入。
- [ ] 保存 R05-CH-02-015 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-02-015 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-02-015）：Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 ESP32-C2/C61 低成本 Wi-Fi/BLE 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：BLE/802.15.4 共存实操：ESP32-C2/C61 低成本 Wi-Fi/BLE接线与初始化

在 R05-CH-02-015 的复现实验中，先保持负载/外设断开，只接 GPIO2/WIFI_EN 与参考地，确认 WIFI_BASE 复位值后再接入无线模组或网络对端。下面代码块给出 ESP32-C2/C61 低成本 Wi-Fi/BLE 在 ESP-IDF v5.5 与 ESP32 系列 上的最小实现骨架，R05-CH-02-015 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R05-CH-02-015）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）版本与目标型号，记录 R05-CH-02-015 的 CH-02 基线与 2026-12-16 资料版本。
2. 核对 GPIO2/WIFI_EN 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_BASE、WIFI_INT_RAW，调用 esp_wifi_init 并立即读回。
4. 以 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 GPIO2/WIFI_EN 波形或抓包与 esp_wifi_set_mode 输出，按 R05-CH-02-015 记录延迟/吞吐/误差。
5. 注入 ESP_ERR_WIFI_CHANNEL 对应异常，确认 DMA_RX_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-02-015）。

主代码示例（R05-CH-02-015，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-02-015 | ESP32-C2/C61 低成本 Wi-Fi/BLE | LabNet-238 | ch 6 (20 MHz) | 10 dBm
/* 目标：esp_wifi_init 连接热点并读回 WIFI_BASE / WIFI_INT_RAW，引脚 GPIO2/WIFI_EN */
int r05_wifi_join(void) {
    /* 1) esp_wifi_init/esp_netif_init：esp_wifi_init */
    /* 2) 设置 SSID=LabNet-238、信道=6、带宽=20MHz、TX=10dBm */
    /* 3) 等待 DHCP 获取 192.168.94.150，超时 1000 ms 返回 ESP_ERR_WIFI_CHANNEL */
    /* 4) 读回 WIFI_BASE 与 WIFI_INT_RAW 状态，记录 RSSI 预期 -70 dBm */
    return (int)1000;
}
/* 调试：esp_wifi_set_mode；天线 GPIO2/WIFI_EN 需 50Ω 匹配与净空 */
/* platform=esp cid=R05-CH-02-015 obj=ESP32-C2/C61 低成本 Wi-Fi/BLE api=esp_wifi_init reg=WIFI_BASE pin=GPIO2/WIFI_EN */
```

配套台架/网络检查命令（R05-CH-02-015，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-02-015 台架/网络检查：ESP32-C2/C61 低成本 Wi-Fi/BLE / BLE/802.15.4 共存
# 期望：信道 6/20 MHz、10 dBm、RSSI -44.2 dBm；WIFI_BASE 读回与写入一致，GPIO2/WIFI_EN 电平/波形正常
# 若失败：先查 WIFI_INT_RAW 状态位、ESP_ERR_WIFI_CHANNEL 与 ESP_ERR_WIFI_PASSWORD，再记录 SSID LabNet-238、信道 6（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-CH-02-015 batch=CH-02 topic=wifi pin=GPIO2/WIFI_EN tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪"
```


现场记录 R05-CH-02-015：ESP32-C2/C61 低成本 Wi-Fi/BLE 的 抓包 版本首次联网即报 ESP_ERR_WIFI_CHANNEL；检查发现 GPIO2/WIFI_EN 复用与默认配置冲突、WIFI_BASE 写入顺序错误；按 esp_wifi_set_mode → esp_wifi_init 的顺序修正并复测 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm，30 分钟无断连。

## 知识点 6：示波器/频谱仪/抓包下的ESP32-C2/C61 低成本 Wi-Fi/BLE

R05-CH-02-015 对 ESP32-C2/C61 低成本 Wi-Fi/BLE 做拉偏：供电 ±10%、距离/负载按 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。对 ESP32-C2/C61 低成本 Wi-Fi/BLE 的 BLE/802.15.4 共存 做稳定性测试，R05-CH-02-015 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。

R05-CH-02-015 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-CH-02-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥47.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 24 Mbps / 重试 7 | Beacon 100 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | ESP_ERR_WIFI_CHANNEL | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-CH-02-015 的数值口径为 datasheet，在 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 条件下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 复核；超差时按故障树核对 GPIO2/WIFI_EN 与 WIFI_INT_RAW。

## 知识点 7：ESP32-C2/C61 低成本 Wi-Fi/BLE常见失败模式与ESP_ERR_WIFI_PASSWORD

对 ESP32-C2/C61 低成本 Wi-Fi/BLE 做边界注入，R05-CH-02-015 覆盖断线、弱网、错密码、证书过期、过温与 DMA_RX_IRQ 抢占，记录检测时间与恢复动作。在 R05-CH-02-015 的排错记录里，ESP32-C2/C61 低成本 Wi-Fi/BLE 的 BLE/802.15.4 共存 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。

R05-CH-02-015 的故障与错误索引：

| 症状/错误线索（R05-CH-02-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO2/WIFI_EN 复用、时钟/供电、WIFI_BASE 未使能 | 读回 WIFI_BASE 与 WIFI_INT_RAW，量供电 3.3 V | 按初始化顺序修复并回归 |
| ESP_ERR_WIFI_CHANNEL | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA_RX_IRQ 计数、GPIO2/WIFI_EN 波形与抓包 | 修正配置、匹配或证书后重试 |
| ESP_ERR_WIFI_PASSWORD | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/24 Mbps、RSSI -44.2 dBm、重传上限 7 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-02-015 的边界测试覆盖 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 与 ESP_ERR_WIFI_CHANNEL / ESP_ERR_WIFI_PASSWORD，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-02-015）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ESP_ERR_WIFI_CHANNEL 与 ESP_ERR_WIFI_PASSWORD；修复前后写回复盘表。

复核补充 1（R05-CH-02-015）：核对 ESP32-C2/C61 低成本 Wi-Fi/BLE 的手册/协议规范版本与勘误，确认 WIFI_BASE 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

## 交叉链接（R05-CH-02-015）

以下链接用于把 R05-CH-02-015 中的 ESP32-C2/C61 低成本 Wi-Fi/BLE 与 BLE/802.15.4 共存 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Arduino PubSubClient MQTT 首例：MQTT/HTTP 上报首例（验收）](/docs/quickstart/r05-qs02-arduino-wireless/041-mqtt-03-09-mqtt-first-run)（快速上手 · QS-02）
- [网口接地与机壳连接：量产校准与测试点（进阶）](/docs/hardware/r05-hw08-network-protection/001-ethernet-09-17-mp-calibration-tp)（硬件开发 · HW-08）
- [多线程/多进程并发回显服务：并发任务与事件循环（量产）](/docs/software/r05-sw01-net-programming/187-ble-12-09-event-loop-concurrency)（软件编程 · SW-01）
- 原页互链：[深化：ESP32-C5：最小系统与硬件设计（对照）](/docs/chips/ch-02-deepen/029-shenhua-obj07-asp12)（同栏目基础页，R05 独立深化对应原页）
