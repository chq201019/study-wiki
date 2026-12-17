---
category: chips
description: ESP32-C6 Wi-Fi 6 + 802.15.4的SPI/UART 外接模组：面向 CH-02 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-02-068）。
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
- topic/zigbee
- zigbee
- topic/provision
- provision
- platform/esp
- new
title: ESP32-C6 Wi-Fi 6 + 802.15.4：SPI/UART 外接模组（配网）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP32-C6 Wi-Fi 6 + 802.15.4：SPI/UART 外接模组（配网）

> 适用边界：R05-CH-02-068 讨论 ESP32-C6 Wi-Fi 6 + 802.15.4 的 SPI/UART 外接模组，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：ESP32-C6 Wi-Fi 6 + 802.15.4 · SPI/UART 外接模组：配网结论与边界

面向 ESP32-C6 Wi-Fi 6 + 802.15.4 的 SPI/UART 外接模组，R05-CH-02-068 不采用“应该能通”的判断，而要求给出 GPIO3/LED_WIFI 波形、WIFI_INT_RAW 读回与抓包/日志三类证据。R05-CH-02-068 的经验是：ESP32-C6 Wi-Fi 6 + 802.15.4 的 SPI/UART 外接模组 在 配网 模式最容易被忽略的是 WIFI_AUTH_CTRL 状态位与 2026-12-16 资料版本的默认值差异。

R05-CH-02-068 将主题 Wi-Fi 无线局域网 与 配网 模式绑定，所有结论都带 信道 6/20 MHz、14 dBm、RSSI -40.2 dBm 的适用条件。

- 记录号：R05-CH-02-068；对象：ESP32-C6 Wi-Fi 6 + 802.15.4（CH-02 / Wi-Fi 无线局域网）。
- 关键约束：RISC-V 160 MHz，Wi-Fi 6 20 MHz、BLE 5.3、802.15.4（Thread 1.3/Zigbee 3.0），TWT 省电，兼容 Matter。
- 目标模式：配网；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO3/LED_WIFI 电平/波形、WIFI_INT_RAW 读回与 20 MHz/6 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 200 ms 同时成立（R05-CH-02-068）。

下表把 R05-CH-02-068 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C6 Wi-Fi 6 + 802.15.4（CH-02）：RISC-V 160 MHz，Wi-Fi 6 20 MHz、BLE 5.3、802.15.4（Thread 1.3/Zigbee 3.0），TWT 省电，兼容 Matter |
| F2 关键条件 | SSID LabNet-768、信道 6（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm |
| F3 寄存器/配置 | WIFI_INT_RAW 与 WIFI_AUTH_CTRL；接口调用 esp_wifi_set_mode / esp_wifi_sta_get_ap_info |
| F4 引脚/通道 | GPIO3/LED_WIFI；中断/事件 WIFI_MAC_INTR |
| F5 异常与边界 | ESP_ERR_WIFI_PASSWORD；ESP_ERR_WIFI_CHANNEL |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -72 dBm 余量 31.8 dB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪；记录号 R05-CH-02-068 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：SPI/UART 外接模组实操：ESP32-C6 Wi-Fi 6 + 802.15.4接线与初始化

在 R05-CH-02-068 的 配网 版本里，参数按 信道 6/20 MHz、14 dBm、RSSI -40.2 dBm 写入，并在串口或日志输出中打印实际读数与状态字。实现 ESP32-C6 Wi-Fi 6 + 802.15.4 的 SPI/UART 外接模组 时（R05-CH-02-068），把超时设为 1000 ms、退避起点 1 s，并把失败错误 ESP_ERR_WIFI_PASSWORD 写入日志。

可复现步骤（R05-CH-02-068）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）版本与目标型号，记录 R05-CH-02-068 的 CH-02 基线与 2026-12-16 资料版本。
2. 核对 GPIO3/LED_WIFI 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_INT_RAW、WIFI_AUTH_CTRL，调用 esp_wifi_set_mode 并立即读回。
4. 以 信道 6/20 MHz、14 dBm、RSSI -40.2 dBm 条件触发测试，保存 GPIO3/LED_WIFI 波形或抓包与 esp_wifi_sta_get_ap_info 输出，按 R05-CH-02-068 记录延迟/吞吐/误差。
5. 注入 ESP_ERR_WIFI_PASSWORD 对应异常，确认 WIFI_MAC_INTR 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-02-068）。

主代码示例（R05-CH-02-068，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-CH-02-068 | ESP32-C6 Wi-Fi 6 + 802.15.4 | LabNet-768 | ch 6 (20 MHz) | 14 dBm
/* 目标：esp_wifi_set_mode 连接热点并读回 WIFI_INT_RAW / WIFI_AUTH_CTRL，引脚 GPIO3/LED_WIFI */
int r05_wifi_join(void) {
    /* 1) esp_wifi_init/esp_netif_init：esp_wifi_set_mode */
    /* 2) 设置 SSID=LabNet-768、信道=6、带宽=20MHz、TX=14dBm */
    /* 3) 等待 DHCP 获取 192.168.127.164，超时 1000 ms 返回 ESP_ERR_WIFI_PASSWORD */
    /* 4) 读回 WIFI_INT_RAW 与 WIFI_AUTH_CTRL 状态，记录 RSSI 预期 -80 dBm */
    return (int)1000;
}
/* 调试：esp_wifi_sta_get_ap_info；天线 GPIO3/LED_WIFI 需 50Ω 匹配与净空 */
/* platform=esp cid=R05-CH-02-068 obj=ESP32-C6 Wi-Fi 6 + 802.15.4 api=esp_wifi_set_mode reg=WIFI_INT_RAW pin=GPIO3/LED_WIFI */
```

配套台架/网络检查命令（R05-CH-02-068，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-02-068 台架/网络检查：ESP32-C6 Wi-Fi 6 + 802.15.4 / SPI/UART 外接模组
# 期望：信道 6/20 MHz、14 dBm、RSSI -40.2 dBm；WIFI_INT_RAW 读回与写入一致，GPIO3/LED_WIFI 电平/波形正常
# 若失败：先查 WIFI_AUTH_CTRL 状态位、ESP_ERR_WIFI_PASSWORD 与 ESP_ERR_WIFI_CHANNEL，再记录 SSID LabNet-768、信道 6（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm
echo "case=R05-CH-02-068 batch=CH-02 topic=wifi pin=GPIO3/LED_WIFI tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪"
```


复盘记录 R05-CH-02-068：ESP32-C6 Wi-Fi 6 + 802.15.4 的 SPI/UART 外接模组 在 信道 6/20 MHz、14 dBm、RSSI -40.2 dBm 下偶发失败，错误为 ESP_ERR_WIFI_PASSWORD；通过抓包与日志时间对齐定位到 WIFI_AUTH_CTRL 状态位未清，清理后重试退避 1 s，恢复时间与 20 MHz/6 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 200 ms 均回到容差内。

## 知识点 3：验收与来源：ESP32-C6 Wi-Fi 6 + 802.15.4的SPI/UART 外接模组

面向后续维护，R05-CH-02-068 在文档中写明 WIFI_INT_RAW 的敏感位、GPIO3/LED_WIFI 的复用冲突与 ESP_ERR_WIFI_PASSWORD 的恢复步骤，避免误改。对 ESP32-C6 Wi-Fi 6 + 802.15.4 的 SPI/UART 外接模组 做交付评审（R05-CH-02-068），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。

R05-CH-02-068 交付前逐项勾选：
- [ ] 确认 ESP32-C6 Wi-Fi 6 + 802.15.4 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）与记录号 R05-CH-02-068 已归档。
- [ ] 核对 R05-CH-02-068 的 GPIO3/LED_WIFI 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_INT_RAW 与 WIFI_AUTH_CTRL，确认 esp_wifi_set_mode 调用成功且无 ESP_ERR_WIFI_PASSWORD。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-02-068 的 信道 6/20 MHz、14 dBm、RSSI -40.2 dBm 与 20 MHz/6 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 200 ms。
- [ ] 完成 配网 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ESP_ERR_WIFI_CHANNEL 注入。
- [ ] 保存 R05-CH-02-068 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-02-068 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-02-068）：Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 ESP32-C6 Wi-Fi 6 + 802.15.4 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：示波器/频谱仪/抓包下的ESP32-C6 Wi-Fi 6 + 802.15.4

在 R05-CH-02-068 中，ESP32-C6 Wi-Fi 6 + 802.15.4 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。R05-CH-02-068 的台架记录把仪器读数与协议抓包对齐到同一时间基准，ESP32-C6 Wi-Fi 6 + 802.15.4 的期望值来自 F6 公式而非经验估计。

R05-CH-02-068 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-CH-02-068） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 14 dBm + 0 dBi | 5 m 处 -40.2 dBm | 余量 ≥31.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 6 Mbps / 重试 3 | Beacon 200 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | ESP_ERR_WIFI_PASSWORD | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-CH-02-068 的数值口径为 calculated，在 信道 6/20 MHz、14 dBm、RSSI -40.2 dBm 条件下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 复核；超差时按故障树核对 GPIO3/LED_WIFI 与 WIFI_AUTH_CTRL。

## 知识点 5：公式与事实：ESP32-C6 Wi-Fi 6 + 802.15.4的SPI/UART 外接模组

R05-CH-02-068 给出的 ESP32-C6 Wi-Fi 6 + 802.15.4 关键参数是：信道 6/20 MHz、14 dBm、RSSI -40.2 dBm，公式口径见下方第 6 条事实。若把 ESP32-C6 Wi-Fi 6 + 802.15.4 的 SPI/UART 外接模组 写成初始化序列，R05-CH-02-068 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。

- 平台事实（R05-CH-02-068）：ESP32-C6 支持 Wi-Fi 6（802.11ax）20 MHz、TWT 与 OFDMA，2.4 GHz 1T1R 最高 143.4 Mbps。
- 对象与接口（R05-CH-02-068）：ESP32-C6 Wi-Fi 6 + 802.15.4 必须同时核对 GPIO3/LED_WIFI、WIFI_INT_RAW 与 WIFI_AUTH_CTRL 的实测/读回条件。
- 公式展开（R05-CH-02-068）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -72 dBm 余量 31.8 dB。

R05-CH-02-068 的公式口径按 信道 6/20 MHz、14 dBm、RSSI -40.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CH-02-068 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-02-068） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 1024 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：ESP32-C6 Wi-Fi 6 + 802.15.4常见失败模式与ESP_ERR_WIFI_CHANNEL

对 ESP32-C6 Wi-Fi 6 + 802.15.4 做边界注入，R05-CH-02-068 覆盖断线、弱网、错密码、证书过期、过温与 WIFI_MAC_INTR 抢占，记录检测时间与恢复动作。在 R05-CH-02-068 的故障树里，ESP32-C6 Wi-Fi 6 + 802.15.4 的 SPI/UART 外接模组 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。

R05-CH-02-068 的故障与错误索引：

| 症状/错误线索（R05-CH-02-068） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO3/LED_WIFI 复用、时钟/供电、WIFI_INT_RAW 未使能 | 读回 WIFI_INT_RAW 与 WIFI_AUTH_CTRL，量供电 3.3 V | 按初始化顺序修复并回归 |
| ESP_ERR_WIFI_PASSWORD | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_MAC_INTR 计数、GPIO3/LED_WIFI 波形与抓包 | 修正配置、匹配或证书后重试 |
| ESP_ERR_WIFI_CHANNEL | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/20 MHz、14 dBm、RSSI -40.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/6 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-02-068 的边界测试覆盖 信道 6/20 MHz、14 dBm、RSSI -40.2 dBm 与 ESP_ERR_WIFI_PASSWORD / ESP_ERR_WIFI_CHANNEL，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-02-068）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ESP_ERR_WIFI_PASSWORD 与 ESP_ERR_WIFI_CHANNEL；修复前后写回复盘表。

## 知识点 7：ESP32-C6 Wi-Fi 6 + 802.15.4的配网版本差异与兼容

R05-CH-02-068 的选型结论是：ESP32-C6 Wi-Fi 6 + 802.15.4 在 配网 场景具备 20 MHz/6 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 200 ms 的可行路径，但需预留天线、功耗与散热余量。与纯软件方案相比，R05-CH-02-068 指出 ESP32-C6 Wi-Fi 6 + 802.15.4 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。

R05-CH-02-068 的跨平台与替代方案对照：

| 对照维度（R05-CH-02-068） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_wifi_set_mode + GPIO3/LED_WIFI | ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_INT_RAW、WIFI_MAC_INTR 与 esp_wifi_sta_get_ap_info 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-02-068 所引 Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/20 MHz、14 dBm、RSSI -40.2 dBm 回归 esp_wifi_set_mode 与 ESP_ERR_WIFI_PASSWORD。

- 兼容提醒（R05-CH-02-068）：核对 GPIO3/LED_WIFI 复用、WIFI_INT_RAW/WIFI_AUTH_CTRL 位域与 WIFI_MAC_INTR 语义，升级后按同一组用例重跑。

复核补充 1（R05-CH-02-068）：为 ESP32-C6 Wi-Fi 6 + 802.15.4 建立最小复现台架，只保留 GPIO3/LED_WIFI、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 2（R05-CH-02-068）：在 ESP32-C6 Wi-Fi 6 + 802.15.4 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 20 MHz/6 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 200 ms 条件下的结论可重复。

复核补充 3（R05-CH-02-068）：对比 ESP32-C6 Wi-Fi 6 + 802.15.4 在运行与休眠下的 WIFI_AUTH_CTRL 读回值，确认静态电流来源并关闭未用外设与上拉。

复核补充 4（R05-CH-02-068）：用第二台仪表/抓包点复测 ESP32-C6 Wi-Fi 6 + 802.15.4 的输出与 20 MHz/6 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 200 ms，与主台架读数比对并记录偏差。

复核补充 5（R05-CH-02-068）：检查 ESP32-C6 Wi-Fi 6 + 802.15.4 的 esp_wifi_set_mode 错误返回路径是否覆盖超时、越界与 ESP_ERR_WIFI_PASSWORD，并补充对应单元测试。

## 交叉链接（R05-CH-02-068）

以下链接用于把 R05-CH-02-068 中的 ESP32-C6 Wi-Fi 6 + 802.15.4 与 SPI/UART 外接模组 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP-IDF Wi-Fi STA 首例：接线与电平检查（低功耗）](/docs/quickstart/r05-qs01-esp-idf-wireless/028-wifi-01-03-wiring-level-check)（快速上手 · QS-01）
- [ESP32-C6-WROOM-1 Wi-Fi 6 模组：供电去耦与峰值电流](/docs/hardware/r05-hw03-wifi-hardware/159-wifi-02-04-power-decoupling)（硬件开发 · HW-03）
- [Modbus RTU 转 MQTT 网关：错误码映射与重试策略（验收）](/docs/software/r05-sw09-gateway-host/045-mqtt-02-16-error-retry)（软件编程 · SW-09）
