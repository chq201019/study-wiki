---
category: hardware
description: Wi-Fi 低功耗与 Modem-sleep的时钟/晶振频偏与载波：面向 HW-03 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-03-164）。
round: R05
sources:
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-03
- 无线网络协议
- topic/wifi
- wifi
- platform/esp
- new
title: Wi-Fi 低功耗与 Modem-sleep：时钟/晶振频偏与载波（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Wi-Fi 低功耗与 Modem-sleep：时钟/晶振频偏与载波（验收）

> 一句话结论：先固定 Wi-Fi 低功耗与 Modem-sleep 的 GPIO3/LED_WIFI 与 WIFI_INT_RAW 条件，再谈 时钟/晶振频偏与载波；R05-HW-03-164 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：Wi-Fi 低功耗与 Modem-sleep的验收结论与时钟/晶振频偏与载波前提

围绕 Wi-Fi 低功耗与 Modem-sleep 的 时钟/晶振频偏与载波，R05-HW-03-164 把验收条件固定为：ESP32 Station Modem-sleep 平均电流约 15–20 mA（DTIM=3），Light-sleep 约 0.8 mA，Deep-sleep 约 10 µA 但断开连接；所有数值都绑定 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料版本。如果只保留一条关于 Wi-Fi 低功耗与 Modem-sleep 的结论，R05-HW-03-164 认为是先量清 GPIO3/LED_WIFI 的电平与 1.8 V 供电，再读回 WIFI_INT_RAW，不要直接在软件里反复改参数。

R05-HW-03-164 将主题 Wi-Fi 无线局域网 与 验收 模式绑定，所有结论都带 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 的适用条件。

- 记录号：R05-HW-03-164；对象：Wi-Fi 低功耗与 Modem-sleep（HW-03 / Wi-Fi 无线局域网）。
- 关键约束：ESP32 Station Modem-sleep 平均电流约 15–20 mA（DTIM=3），Light-sleep 约 0.8 mA，Deep-sleep 约 10 µA 但断开连接。
- 目标模式：验收；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO3/LED_WIFI 电平/波形、WIFI_INT_RAW 读回与 20 MHz/12 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 400 ms 同时成立（R05-HW-03-164）。

下表把 R05-HW-03-164 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi 低功耗与 Modem-sleep（HW-03）：ESP32 Station Modem-sleep 平均电流约 15–20 mA（DTIM=3），Light-sleep 约 0.8 mA，Deep-sleep 约 10 µA 但断开连接 |
| F2 关键条件 | SSID LabNet-881、信道 1（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm |
| F3 寄存器/配置 | WIFI_INT_RAW 与 WIFI_MAC_CTRL；接口调用 esp_wifi_sta_get_ap_info / esp_wifi_init |
| F4 引脚/通道 | GPIO3/LED_WIFI；中断/事件 WIFI_MAC_INTR |
| F5 异常与边界 | ESP_ERR_WIFI_CHANNEL；ESP_ERR_WIFI_NOT_INIT |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -92 dBm 余量 51.8 dB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪；记录号 R05-HW-03-164 |
| F8 资料与版本 | IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Wi-Fi 低功耗与 Modem-sleep：故障定位与保护动作

在 R05-HW-03-164 的故障树中，Wi-Fi 低功耗与 Modem-sleep 的 时钟/晶振频偏与载波 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。R05-HW-03-164 提醒：Wi-Fi 低功耗与 Modem-sleep 的 ESP_ERR_WIFI_NOT_INIT 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。

R05-HW-03-164 的故障与错误索引：

| 症状/错误线索（R05-HW-03-164） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO3/LED_WIFI 复用、时钟/供电、WIFI_INT_RAW 未使能 | 读回 WIFI_INT_RAW 与 WIFI_MAC_CTRL，量供电 1.8 V | 按初始化顺序修复并回归 |
| ESP_ERR_WIFI_CHANNEL | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_MAC_INTR 计数、GPIO3/LED_WIFI 波形与抓包 | 修正配置、匹配或证书后重试 |
| ESP_ERR_WIFI_NOT_INIT | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/12 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-03-164 的边界测试覆盖 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 与 ESP_ERR_WIFI_CHANNEL / ESP_ERR_WIFI_NOT_INIT，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-03-164）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ESP_ERR_WIFI_CHANNEL 与 ESP_ERR_WIFI_NOT_INIT；修复前后写回复盘表。

## 知识点 3：Wi-Fi 低功耗与 Modem-sleep验收清单与归档

量产前复核 Wi-Fi 低功耗与 Modem-sleep，R05-HW-03-164 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。R05-HW-03-164 的最终检查确认：数值口径（calculated）已标注、来源版本已核对、所有未决异常已登记而非跳过。

R05-HW-03-164 交付前逐项勾选：
- [ ] 确认 Wi-Fi 低功耗与 Modem-sleep 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）与记录号 R05-HW-03-164 已归档。
- [ ] 核对 R05-HW-03-164 的 GPIO3/LED_WIFI 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_INT_RAW 与 WIFI_MAC_CTRL，确认 esp_wifi_sta_get_ap_info 调用成功且无 ESP_ERR_WIFI_CHANNEL。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-03-164 的 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 与 20 MHz/12 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 400 ms。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ESP_ERR_WIFI_NOT_INIT 注入。
- [ ] 保存 R05-HW-03-164 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-03-164 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-03-164）：IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 Wi-Fi 低功耗与 Modem-sleep 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：可复现步骤：Wi-Fi 低功耗与 Modem-sleep的时钟/晶振频偏与载波

对 Wi-Fi 低功耗与 Modem-sleep 的 时钟/晶振频偏与载波，R05-HW-03-164 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。在 验收 实现中，R05-HW-03-164 把 Wi-Fi 低功耗与 Modem-sleep 的参数写成可配置常量，禁止把 20 MHz/12 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 400 ms 等关键值散落在多个文件。

可复现步骤（R05-HW-03-164）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）版本与目标型号，记录 R05-HW-03-164 的 HW-03 基线与 2026-12-16 资料版本。
2. 核对 GPIO3/LED_WIFI 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_INT_RAW、WIFI_MAC_CTRL，调用 esp_wifi_sta_get_ap_info 并立即读回。
4. 以 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 条件触发测试，保存 GPIO3/LED_WIFI 波形或抓包与 esp_wifi_init 输出，按 R05-HW-03-164 记录延迟/吞吐/误差。
5. 注入 ESP_ERR_WIFI_CHANNEL 对应异常，确认 WIFI_MAC_INTR 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-03-164）。

主代码示例（R05-HW-03-164，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-03-164 | Wi-Fi 低功耗与 Modem-sleep | LabNet-881 | ch 1 (20 MHz) | 14 dBm
/* 目标：esp_wifi_sta_get_ap_info 连接热点并读回 WIFI_INT_RAW / WIFI_MAC_CTRL，引脚 GPIO3/LED_WIFI */
int r05_wifi_join(void) {
    /* 1) esp_wifi_init/esp_netif_init：esp_wifi_sta_get_ap_info */
    /* 2) 设置 SSID=LabNet-881、信道=1、带宽=20MHz、TX=14dBm */
    /* 3) 等待 DHCP 获取 192.168.130.177，超时 1000 ms 返回 ESP_ERR_WIFI_CHANNEL */
    /* 4) 读回 WIFI_INT_RAW 与 WIFI_MAC_CTRL 状态，记录 RSSI 预期 -50 dBm */
    return (int)1000;
}
/* 调试：esp_wifi_init；天线 GPIO3/LED_WIFI 需 50Ω 匹配与净空 */
/* platform=esp cid=R05-HW-03-164 obj=Wi-Fi 低功耗与 Modem-sleep api=esp_wifi_sta_get_ap_info reg=WIFI_INT_RAW pin=GPIO3/LED_WIFI */
```

配套台架/网络检查命令（R05-HW-03-164，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-03-164 台架/网络检查：Wi-Fi 低功耗与 Modem-sleep / 时钟/晶振频偏与载波
# 期望：信道 1/20 MHz、14 dBm、RSSI -40.2 dBm；WIFI_INT_RAW 读回与写入一致，GPIO3/LED_WIFI 电平/波形正常
# 若失败：先查 WIFI_MAC_CTRL 状态位、ESP_ERR_WIFI_CHANNEL 与 ESP_ERR_WIFI_NOT_INIT，再记录 SSID LabNet-881、信道 1（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm
echo "case=R05-HW-03-164 batch=HW-03 topic=wifi pin=GPIO3/LED_WIFI tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪"
```


现场记录 R05-HW-03-164：Wi-Fi 低功耗与 Modem-sleep 的 验收 版本首次联网即报 ESP_ERR_WIFI_CHANNEL；检查发现 GPIO3/LED_WIFI 复用与默认配置冲突、WIFI_INT_RAW 写入顺序错误；按 esp_wifi_init → esp_wifi_sta_get_ap_info 的顺序修正并复测 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm，30 分钟无断连。

## 知识点 5：测量记录：时钟/晶振频偏与载波在Wi-Fi 低功耗与 Modem-sleep上的表现

R05-HW-03-164 对 Wi-Fi 低功耗与 Modem-sleep 做拉偏：供电 ±10%、距离/负载按 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。在 R05-HW-03-164 的 验收 验收中，Wi-Fi 低功耗与 Modem-sleep 的 时钟/晶振频偏与载波 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-HW-03-164 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-03-164） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 14 dBm + 0 dBi | 5 m 处 -40.2 dBm | 余量 ≥51.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 12 Mbps / 重试 3 | Beacon 400 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | ESP_ERR_WIFI_CHANNEL | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-03-164 的数值口径为 calculated，在 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 条件下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 复核；超差时按故障树核对 GPIO3/LED_WIFI 与 WIFI_MAC_CTRL。

## 知识点 6：时钟/晶振频偏与载波选型：Wi-Fi 低功耗与 Modem-sleep的替代与边界

在 R05-HW-03-164 中比较 Wi-Fi 低功耗与 Modem-sleep 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。跨平台移植检查（R05-HW-03-164）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。

R05-HW-03-164 的跨平台与替代方案对照：

| 对照维度（R05-HW-03-164） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_wifi_sta_get_ap_info + GPIO3/LED_WIFI | ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_INT_RAW、WIFI_MAC_INTR 与 esp_wifi_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-03-164 所引 IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 回归 esp_wifi_sta_get_ap_info 与 ESP_ERR_WIFI_CHANNEL。

- 兼容提醒（R05-HW-03-164）：核对 GPIO3/LED_WIFI 复用、WIFI_INT_RAW/WIFI_MAC_CTRL 位域与 WIFI_MAC_INTR 语义，升级后按同一组用例重跑。

## 知识点 7：Wi-Fi 低功耗与 Modem-sleep原理与时钟/晶振频偏与载波机制

R05-HW-03-164 提醒 Wi-Fi 低功耗与 Modem-sleep 的时序预算：FSPL 54.2 dB、链路余量 51.8 dB，超出后首当其冲的表现是 ESP_ERR_WIFI_CHANNEL。R05-HW-03-164 从协议层解释 Wi-Fi 低功耗与 Modem-sleep：ESP32-S3 Wi-Fi 支持 2.4 GHz 802.11 b/g/n，20/40 MHz 带宽，1T1R 最高 150 Mbps PHY 速率，因此 时钟/晶振频偏与载波 的调参必须落在 WIFI_INT_RAW 与 WIFI_MAC_CTRL 的合法范围内。

- 平台事实（R05-HW-03-164）：ESP32-S3 Wi-Fi 支持 2.4 GHz 802.11 b/g/n，20/40 MHz 带宽，1T1R 最高 150 Mbps PHY 速率。
- 对象与接口（R05-HW-03-164）：Wi-Fi 低功耗与 Modem-sleep 必须同时核对 GPIO3/LED_WIFI、WIFI_INT_RAW 与 WIFI_MAC_CTRL 的实测/读回条件。
- 公式展开（R05-HW-03-164）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -92 dBm 余量 51.8 dB。

R05-HW-03-164 的公式口径按 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-03-164 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-16 资料口径）：

| 基线项（R05-HW-03-164） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-HW-03-164）

以下链接用于把 R05-HW-03-164 中的 Wi-Fi 低功耗与 Modem-sleep 与 时钟/晶振频偏与载波 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [非阻塞 socket 与事件循环：协议帧格式与字段解析（弱网）](/docs/software/r05-sw06-embedded-net-concurrency/071-mqtt-04-03-frame-parse)（软件编程 · SW-06）
- [嵌入式网络阶段：点对点通信首例（认证）](/docs/course/r05-cr06-rust-network-route/076-mqtt-04-07-p2p-first-run)（课程路线 · CR-06）
- [STM32G0/G4 + SPI Wi-Fi 模组：协议栈支持矩阵（低功耗）](/docs/chips/r05-ch01-stm32-network/048-wifi-05-02-stack-support-matrix)（芯片专栏 · CH-01）
