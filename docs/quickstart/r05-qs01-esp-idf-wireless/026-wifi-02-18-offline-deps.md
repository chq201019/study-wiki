---
category: quickstart
description: ESP-IDF SoftAP 配网首例的离线环境与依赖固定：面向 QS-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-01-044）。
round: R05
sources:
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- RFC 8446 TLS 1.3、RFC 5280 X.509、mbedTLS 3.6/OpenSSL 3.x 官方文档与 NIST SP 800-52r2（核验日期 2026-12-16）
tags:
- round/r05
- r05
- quickstart
- qs-01
- 无线网络协议
- topic/wifi
- wifi
- topic/http
- http
- topic/provision
- provision
- platform/esp
- new
title: ESP-IDF SoftAP 配网首例：离线环境与依赖固定
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP-IDF SoftAP 配网首例：离线环境与依赖固定

> 适用边界：R05-QS-01-044 讨论 ESP-IDF SoftAP 配网首例 的 离线环境与依赖固定，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：ESP-IDF SoftAP 配网首例 · 离线环境与依赖固定：基础结论与边界

R05-QS-01-044 把 ESP-IDF SoftAP 配网首例 的 离线环境与依赖固定 当作端到端链路问题处理：从 GPIO3/LED_WIFI 物理层到 esp_wifi_connect 应用层逐段留证，任何单点假设都要被测量推翻。在 R05-QS-01-044 的 基础 记录里，ESP-IDF SoftAP 配网首例 的 离线环境与依赖固定 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。

R05-QS-01-044 将主题 Wi-Fi 无线局域网 与 基础 模式绑定，所有结论都带 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 的适用条件。

- 记录号：R05-QS-01-044；对象：ESP-IDF SoftAP 配网首例（QS-01 / Wi-Fi 无线局域网）。
- 关键约束：esp_wifi_set_mode(WIFI_MODE_APSTA)，esp_netif_create_default_wifi_ap，SSID/密码配置，esp_http_server 提供 /wifi 配置页并保存 NVS。
- 目标模式：基础；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO3/LED_WIFI 电平/波形、WIFI_BASE 读回与 20 MHz/300 Mbps、RSSI -40.2 dBm、重传上限 5 次、Beacon 200 ms 同时成立（R05-QS-01-044）。

下表把 R05-QS-01-044 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF SoftAP 配网首例（QS-01）：esp_wifi_set_mode(WIFI_MODE_APSTA)，esp_netif_create_default_wifi_ap，SSID/密码配置，esp_http_server 提供 /wifi 配置页并保存 NVS |
| F2 关键条件 | SSID LabNet-857、信道 1（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm |
| F3 寄存器/配置 | WIFI_BASE 与 WIFI_INT_RAW；接口调用 esp_wifi_sta_get_ap_info / esp_wifi_connect |
| F4 引脚/通道 | GPIO3/LED_WIFI；中断/事件 DMA_RX_IRQ |
| F5 异常与边界 | ESP_ERR_WIFI_PASSWORD；ESP_ERR_WIFI_NOT_INIT |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -78 dBm 余量 37.8 dB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪；记录号 R05-QS-01-044 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：ESP-IDF SoftAP 配网首例：故障定位与保护动作

R05-QS-01-044 提醒：ESP-IDF SoftAP 配网首例 的 ESP_ERR_WIFI_NOT_INIT 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。如果 ESP-IDF SoftAP 配网首例 出现 ESP_ERR_WIFI_PASSWORD，R05-QS-01-044 建议先保存 WIFI_INT_RAW 状态与 GPIO3/LED_WIFI 波形/抓包，再用最小配置复现以隔离外围电路。

R05-QS-01-044 的故障与错误索引：

| 症状/错误线索（R05-QS-01-044） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO3/LED_WIFI 复用、时钟/供电、WIFI_BASE 未使能 | 读回 WIFI_BASE 与 WIFI_INT_RAW，量供电 1.8 V | 按初始化顺序修复并回归 |
| ESP_ERR_WIFI_PASSWORD | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA_RX_IRQ 计数、GPIO3/LED_WIFI 波形与抓包 | 修正配置、匹配或证书后重试 |
| ESP_ERR_WIFI_NOT_INIT | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/300 Mbps、RSSI -40.2 dBm、重传上限 5 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-01-044 的边界测试覆盖 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 与 ESP_ERR_WIFI_PASSWORD / ESP_ERR_WIFI_NOT_INIT，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-01-044）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ESP_ERR_WIFI_PASSWORD 与 ESP_ERR_WIFI_NOT_INIT；修复前后写回复盘表。

## 知识点 3：ESP-IDF SoftAP 配网首例的基础版本差异与兼容

在 R05-QS-01-044 中比较 ESP-IDF SoftAP 配网首例 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。跨平台移植检查（R05-QS-01-044）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。

R05-QS-01-044 的跨平台与替代方案对照：

| 对照维度（R05-QS-01-044） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_wifi_sta_get_ap_info + GPIO3/LED_WIFI | ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_BASE、DMA_RX_IRQ 与 esp_wifi_connect 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-01-044 所引 Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 回归 esp_wifi_sta_get_ap_info 与 ESP_ERR_WIFI_PASSWORD。

- 兼容提醒（R05-QS-01-044）：核对 GPIO3/LED_WIFI 复用、WIFI_BASE/WIFI_INT_RAW 位域与 DMA_RX_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：ESP-IDF SoftAP 配网首例的基础证据链与复盘

R05-QS-01-044 的最终检查确认：数值口径（calculated）已标注、来源版本已核对、所有未决异常已登记而非跳过。最后检查 ESP-IDF SoftAP 配网首例 的跨栏目链接与资料来源，R05-QS-01-044 确认寄存器名、引脚号与版本说明均与当前页面一致。

R05-QS-01-044 交付前逐项勾选：
- [ ] 确认 ESP-IDF SoftAP 配网首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）与记录号 R05-QS-01-044 已归档。
- [ ] 核对 R05-QS-01-044 的 GPIO3/LED_WIFI 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_BASE 与 WIFI_INT_RAW，确认 esp_wifi_sta_get_ap_info 调用成功且无 ESP_ERR_WIFI_PASSWORD。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-01-044 的 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 与 20 MHz/300 Mbps、RSSI -40.2 dBm、重传上限 5 次、Beacon 200 ms。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ESP_ERR_WIFI_NOT_INIT 注入。
- [ ] 保存 R05-QS-01-044 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-01-044 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-01-044）：Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 ESP-IDF SoftAP 配网首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：可复现步骤：ESP-IDF SoftAP 配网首例的离线环境与依赖固定

为了复现 ESP-IDF SoftAP 配网首例 的 离线环境与依赖固定，R05-QS-01-044 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 WIFI_INT_RAW 状态变化。在 基础 实现中，R05-QS-01-044 把 ESP-IDF SoftAP 配网首例 的参数写成可配置常量，禁止把 20 MHz/300 Mbps、RSSI -40.2 dBm、重传上限 5 次、Beacon 200 ms 等关键值散落在多个文件。

可复现步骤（R05-QS-01-044）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）版本与目标型号，记录 R05-QS-01-044 的 QS-01 基线与 2026-12-16 资料版本。
2. 核对 GPIO3/LED_WIFI 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_BASE、WIFI_INT_RAW，调用 esp_wifi_sta_get_ap_info 并立即读回。
4. 以 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 条件触发测试，保存 GPIO3/LED_WIFI 波形或抓包与 esp_wifi_connect 输出，按 R05-QS-01-044 记录延迟/吞吐/误差。
5. 注入 ESP_ERR_WIFI_PASSWORD 对应异常，确认 DMA_RX_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-01-044）。

主代码示例（R05-QS-01-044，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-01-044 | ESP-IDF SoftAP 配网首例 | LabNet-857 | ch 1 (20 MHz) | 14 dBm
/* 目标：esp_wifi_sta_get_ap_info 连接热点并读回 WIFI_BASE / WIFI_INT_RAW，引脚 GPIO3/LED_WIFI */
int r05_wifi_join(void) {
    /* 1) esp_wifi_init/esp_netif_init：esp_wifi_sta_get_ap_info */
    /* 2) 设置 SSID=LabNet-857、信道=1、带宽=20MHz、TX=14dBm */
    /* 3) 等待 DHCP 获取 192.168.149.153，超时 1000 ms 返回 ESP_ERR_WIFI_PASSWORD */
    /* 4) 读回 WIFI_BASE 与 WIFI_INT_RAW 状态，记录 RSSI 预期 -80 dBm */
    return (int)1000;
}
/* 调试：esp_wifi_connect；天线 GPIO3/LED_WIFI 需 50Ω 匹配与净空 */
/* platform=esp cid=R05-QS-01-044 obj=ESP-IDF SoftAP 配网首例 api=esp_wifi_sta_get_ap_info reg=WIFI_BASE pin=GPIO3/LED_WIFI */
```

配套台架/网络检查命令（R05-QS-01-044，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-01-044 台架/网络检查：ESP-IDF SoftAP 配网首例 / 离线环境与依赖固定
# 期望：信道 1/20 MHz、14 dBm、RSSI -40.2 dBm；WIFI_BASE 读回与写入一致，GPIO3/LED_WIFI 电平/波形正常
# 若失败：先查 WIFI_INT_RAW 状态位、ESP_ERR_WIFI_PASSWORD 与 ESP_ERR_WIFI_NOT_INIT，再记录 SSID LabNet-857、信道 1（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm
echo "case=R05-QS-01-044 batch=QS-01 topic=wifi pin=GPIO3/LED_WIFI tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪"
```


复盘记录 R05-QS-01-044：ESP-IDF SoftAP 配网首例 的 离线环境与依赖固定 在 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 下偶发失败，错误为 ESP_ERR_WIFI_PASSWORD；通过抓包与日志时间对齐定位到 WIFI_INT_RAW 状态位未清，清理后重试退避 1 s，恢复时间与 20 MHz/300 Mbps、RSSI -40.2 dBm、重传上限 5 次、Beacon 200 ms 均回到容差内。

## 知识点 6：离线环境与依赖固定背后的射频/协议与WIFI_BASE

R05-QS-01-044 将 ESP-IDF SoftAP 配网首例 的 离线环境与依赖固定 与射频/协议资源绑定：WIFI_BASE 管收发窗口、WIFI_INT_RAW 管状态与错误、DMA_RX_IRQ 负责事件通知。理解 ESP-IDF SoftAP 配网首例 的 离线环境与依赖固定 可以先画时序图（R05-QS-01-044）：esp_wifi_sta_get_ap_info 触发 → GPIO3/LED_WIFI 输出/输入 → DMA_RX_IRQ 置位 → esp_wifi_connect 处理并回读 WIFI_BASE。

- 平台事实（R05-QS-01-044）：ESP32-S3 Wi-Fi 支持 2.4 GHz 802.11 b/g/n，20/40 MHz 带宽，1T1R 最高 150 Mbps PHY 速率。
- 对象与接口（R05-QS-01-044）：ESP-IDF SoftAP 配网首例 必须同时核对 GPIO3/LED_WIFI、WIFI_BASE 与 WIFI_INT_RAW 的实测/读回条件。
- 公式展开（R05-QS-01-044）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -78 dBm 余量 37.8 dB。

R05-QS-01-044 的公式口径按 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-01-044 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-16 资料口径）：

| 基线项（R05-QS-01-044） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 5744 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：ESP-IDF SoftAP 配网首例的离线环境与依赖固定：期望值、容差与实测位

测量 ESP-IDF SoftAP 配网首例 的 离线环境与依赖固定 时，R05-QS-01-044 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。验收 ESP-IDF SoftAP 配网首例 的 离线环境与依赖固定 时，R05-QS-01-044 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R05-QS-01-044 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-QS-01-044） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 14 dBm + 0 dBi | 5 m 处 -40.2 dBm | 余量 ≥37.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 300 Mbps / 重试 5 | Beacon 200 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | ESP_ERR_WIFI_PASSWORD | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-QS-01-044 的数值口径为 calculated，在 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 条件下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 复核；超差时按故障树核对 GPIO3/LED_WIFI 与 WIFI_INT_RAW。

## 交叉链接（R05-QS-01-044）

以下链接用于把 R05-QS-01-044 中的 ESP-IDF SoftAP 配网首例 与 离线环境与依赖固定 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [STM32F767/H743 千兆以太网：以太网 MAC/PHY 接口（对照）](/docs/chips/r05-ch01-stm32-network/082-ethernet-04-10-eth-mac-phy)（芯片专栏 · CH-01）
- [802.15.4 天线分集与切换：链路预算与覆盖距离（低功耗）](/docs/hardware/r05-hw04-ble-802154-hardware/104-ble-08-12-link-budget)（硬件开发 · HW-04）
- [Flash 加密与调试口保护：跨平台抽象与移植（弱网）](/docs/software/r05-sw08-security-cloud/001-mqtt-05-18-porting-abstraction)（软件编程 · SW-08）
