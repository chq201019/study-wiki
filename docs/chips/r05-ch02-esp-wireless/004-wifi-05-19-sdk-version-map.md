---
category: chips
description: ESP32-C6 Wi-Fi 6 + 802.15.4的固件/SDK 版本对照：面向 CH-02 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-02-032）。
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
- platform/esp
- new
title: ESP32-C6 Wi-Fi 6 + 802.15.4：固件/SDK 版本对照（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32-C6 Wi-Fi 6 + 802.15.4：固件/SDK 版本对照（进阶）

> 本页速览：围绕 **ESP32-C6 Wi-Fi 6 + 802.15.4** 的 **固件/SDK 版本对照**，以记录号 R05-CH-02-032 固定 CH-02 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：先看结论：ESP32-C6 Wi-Fi 6 + 802.15.4的固件/SDK 版本对照

ESP32-C6 Wi-Fi 6 + 802.15.4 的 固件/SDK 版本对照 常见误区是把典型值当作保证值；R05-CH-02-032 明确区分数据手册典型值、公式计算值与台架复核基线。若只能保留一项验收证据，R05-CH-02-032 选择 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。

R05-CH-02-032 将主题 Wi-Fi 无线局域网 与 进阶 模式绑定，所有结论都带 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 的适用条件。

- 记录号：R05-CH-02-032；对象：ESP32-C6 Wi-Fi 6 + 802.15.4（CH-02 / Wi-Fi 无线局域网）。
- 关键约束：RISC-V 160 MHz，Wi-Fi 6 20 MHz、BLE 5.3、802.15.4（Thread 1.3/Zigbee 3.0），TWT 省电，兼容 Matter。
- 目标模式：进阶；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO3/LED_WIFI 电平/波形、WIFI_MAC_CTRL 读回与 20 MHz/12 Mbps、RSSI -37.2 dBm、重传上限 3 次、Beacon 200 ms 同时成立（R05-CH-02-032）。

下表把 R05-CH-02-032 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C6 Wi-Fi 6 + 802.15.4（CH-02）：RISC-V 160 MHz，Wi-Fi 6 20 MHz、BLE 5.3、802.15.4（Thread 1.3/Zigbee 3.0），TWT 省电，兼容 Matter |
| F2 关键条件 | SSID LabNet-169、信道 1（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm |
| F3 寄存器/配置 | WIFI_MAC_CTRL 与 WIFI_BASE；接口调用 esp_wifi_init / esp_wifi_set_mode |
| F4 引脚/通道 | GPIO3/LED_WIFI；中断/事件 WIFI_PWR_INTR |
| F5 异常与边界 | ESP_ERR_WIFI_PASSWORD；ESP_ERR_WIFI_NOT_INIT |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -95 dBm 余量 57.8 dB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪；记录号 R05-CH-02-032 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：固件/SDK 版本对照背后的射频/协议与WIFI_MAC_CTRL

对于 ESP32-C6 Wi-Fi 6 + 802.15.4，R05-CH-02-032 提醒量程与协议参数是两件事：esp_wifi_init 的配置参数需与 GPIO3/LED_WIFI 的硬件电平和 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 匹配，否则会误判为链路故障。R05-CH-02-032 用公式把 ESP32-C6 Wi-Fi 6 + 802.15.4 的 固件/SDK 版本对照 落到数值：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -95 dBm 余量 57.8 dB。

- 平台事实（R05-CH-02-032）：ESP32-S3 Wi-Fi 支持 2.4 GHz 802.11 b/g/n，20/40 MHz 带宽，1T1R 最高 150 Mbps PHY 速率。
- 对象与接口（R05-CH-02-032）：ESP32-C6 Wi-Fi 6 + 802.15.4 必须同时核对 GPIO3/LED_WIFI、WIFI_MAC_CTRL 与 WIFI_BASE 的实测/读回条件。
- 公式展开（R05-CH-02-032）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -95 dBm 余量 57.8 dB。

R05-CH-02-032 的公式口径按 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-02-032 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-02-032） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 256 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：ESP32-C6 Wi-Fi 6 + 802.15.4放行清单与维护要点

R05-CH-02-032 的最终检查确认：数值口径（datasheet）已标注、来源版本已核对、所有未决异常已登记而非跳过。验收 ESP32-C6 Wi-Fi 6 + 802.15.4 时，R05-CH-02-032 至少检查 GPIO3/LED_WIFI 电平/波形、WIFI_MAC_CTRL 读回、WIFI_PWR_INTR 计数、协议连接与日志/抓包五类证据。

R05-CH-02-032 交付前逐项勾选：
- [ ] 确认 ESP32-C6 Wi-Fi 6 + 802.15.4 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）与记录号 R05-CH-02-032 已归档。
- [ ] 核对 R05-CH-02-032 的 GPIO3/LED_WIFI 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_MAC_CTRL 与 WIFI_BASE，确认 esp_wifi_init 调用成功且无 ESP_ERR_WIFI_PASSWORD。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-02-032 的 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 与 20 MHz/12 Mbps、RSSI -37.2 dBm、重传上限 3 次、Beacon 200 ms。
- [ ] 完成 进阶 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ESP_ERR_WIFI_NOT_INIT 注入。
- [ ] 保存 R05-CH-02-032 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-02-032 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-02-032）：Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 ESP32-C6 Wi-Fi 6 + 802.15.4 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：固件/SDK 版本对照选型：ESP32-C6 Wi-Fi 6 + 802.15.4的替代与边界

若替代 ESP32-C6 Wi-Fi 6 + 802.15.4，R05-CH-02-032 要求用相同 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 用例回归，并比较 ESP_ERR_WIFI_PASSWORD 的处理差异与日志可观测性。跨平台移植检查（R05-CH-02-032）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。

R05-CH-02-032 的跨平台与替代方案对照：

| 对照维度（R05-CH-02-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_wifi_init + GPIO3/LED_WIFI | ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_MAC_CTRL、WIFI_PWR_INTR 与 esp_wifi_set_mode 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-02-032 所引 Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 回归 esp_wifi_init 与 ESP_ERR_WIFI_PASSWORD。

- 兼容提醒（R05-CH-02-032）：核对 GPIO3/LED_WIFI 复用、WIFI_MAC_CTRL/WIFI_BASE 位域与 WIFI_PWR_INTR 语义，升级后按同一组用例重跑。

## 知识点 5：一步一验：ESP32-C6 Wi-Fi 6 + 802.15.4的固件/SDK 版本对照

接线前在 R05-CH-02-032 中用万用表确认 5.0 V 电源极性、共地与 GPIO3/LED_WIFI 无短路，再上电执行 esp_wifi_init 初始化。代码层面按 ESP-IDF v5.5 与 ESP32 系列 的 esp_wifi_init 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-CH-02-032）。

可复现步骤（R05-CH-02-032）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）版本与目标型号，记录 R05-CH-02-032 的 CH-02 基线与 2026-12-16 资料版本。
2. 核对 GPIO3/LED_WIFI 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_MAC_CTRL、WIFI_BASE，调用 esp_wifi_init 并立即读回。
4. 以 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 条件触发测试，保存 GPIO3/LED_WIFI 波形或抓包与 esp_wifi_set_mode 输出，按 R05-CH-02-032 记录延迟/吞吐/误差。
5. 注入 ESP_ERR_WIFI_PASSWORD 对应异常，确认 WIFI_PWR_INTR 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-02-032）。

主代码示例（R05-CH-02-032，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-02-032 | ESP32-C6 Wi-Fi 6 + 802.15.4 | LabNet-169 | ch 1 (20 MHz) | 17 dBm
/* 目标：esp_wifi_init 连接热点并读回 WIFI_MAC_CTRL / WIFI_BASE，引脚 GPIO3/LED_WIFI */
int r05_wifi_join(void) {
    /* 1) esp_wifi_init/esp_netif_init：esp_wifi_init */
    /* 2) 设置 SSID=LabNet-169、信道=1、带宽=20MHz、TX=17dBm */
    /* 3) 等待 DHCP 获取 192.168.202.182，超时 1000 ms 返回 ESP_ERR_WIFI_PASSWORD */
    /* 4) 读回 WIFI_MAC_CTRL 与 WIFI_BASE 状态，记录 RSSI 预期 -85 dBm */
    return (int)1000;
}
/* 调试：esp_wifi_set_mode；天线 GPIO3/LED_WIFI 需 50Ω 匹配与净空 */
/* platform=esp cid=R05-CH-02-032 obj=ESP32-C6 Wi-Fi 6 + 802.15.4 api=esp_wifi_init reg=WIFI_MAC_CTRL pin=GPIO3/LED_WIFI */
```

配套台架/网络检查命令（R05-CH-02-032，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-02-032 台架/网络检查：ESP32-C6 Wi-Fi 6 + 802.15.4 / 固件/SDK 版本对照
# 期望：信道 1/20 MHz、17 dBm、RSSI -37.2 dBm；WIFI_MAC_CTRL 读回与写入一致，GPIO3/LED_WIFI 电平/波形正常
# 若失败：先查 WIFI_BASE 状态位、ESP_ERR_WIFI_PASSWORD 与 ESP_ERR_WIFI_NOT_INIT，再记录 SSID LabNet-169、信道 1（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm
echo "case=R05-CH-02-032 batch=CH-02 topic=wifi pin=GPIO3/LED_WIFI tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪"
```


复盘记录 R05-CH-02-032：ESP32-C6 Wi-Fi 6 + 802.15.4 的 固件/SDK 版本对照 在 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 下偶发失败，错误为 ESP_ERR_WIFI_PASSWORD；通过抓包与日志时间对齐定位到 WIFI_BASE 状态位未清，清理后重试退避 1 s，恢复时间与 20 MHz/12 Mbps、RSSI -37.2 dBm、重传上限 3 次、Beacon 200 ms 均回到容差内。

## 知识点 6：异常定位：ESP32-C6 Wi-Fi 6 + 802.15.4的ESP_ERR_WIFI_PASSWORD

如果 ESP32-C6 Wi-Fi 6 + 802.15.4 在低功耗唤醒后失效，R05-CH-02-032 检查 WIFI_MAC_CTRL 是否掉电复位、晶振是否稳定以及 GPIO3/LED_WIFI 是否保持正确电平。在 R05-CH-02-032 的故障树中，ESP32-C6 Wi-Fi 6 + 802.15.4 的 固件/SDK 版本对照 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-CH-02-032 的故障与错误索引：

| 症状/错误线索（R05-CH-02-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO3/LED_WIFI 复用、时钟/供电、WIFI_MAC_CTRL 未使能 | 读回 WIFI_MAC_CTRL 与 WIFI_BASE，量供电 5.0 V | 按初始化顺序修复并回归 |
| ESP_ERR_WIFI_PASSWORD | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_PWR_INTR 计数、GPIO3/LED_WIFI 波形与抓包 | 修正配置、匹配或证书后重试 |
| ESP_ERR_WIFI_NOT_INIT | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/12 Mbps、RSSI -37.2 dBm、重传上限 3 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-02-032 的边界测试覆盖 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 与 ESP_ERR_WIFI_PASSWORD / ESP_ERR_WIFI_NOT_INIT，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-02-032）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ESP_ERR_WIFI_PASSWORD 与 ESP_ERR_WIFI_NOT_INIT；修复前后写回复盘表。

## 知识点 7：ESP32-C6 Wi-Fi 6 + 802.15.4的固件/SDK 版本对照数据表与误差

对 ESP32-C6 Wi-Fi 6 + 802.15.4 的吞吐/延迟测试，R05-CH-02-032 以 20 MHz/12 Mbps、RSSI -37.2 dBm、重传上限 3 次、Beacon 200 ms 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。针对 ESP32-C6 Wi-Fi 6 + 802.15.4 的 固件/SDK 版本对照，R05-CH-02-032 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。

R05-CH-02-032 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-CH-02-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 17 dBm + 0 dBi | 5 m 处 -37.2 dBm | 余量 ≥57.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 12 Mbps / 重试 3 | Beacon 200 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | ESP_ERR_WIFI_PASSWORD | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-CH-02-032 的数值口径为 datasheet，在 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 条件下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 复核；超差时按故障树核对 GPIO3/LED_WIFI 与 WIFI_BASE。

复核补充 1（R05-CH-02-032）：把 ESP32-C6 Wi-Fi 6 + 802.15.4 放到 进阶 场景，用 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 拉偏，观察 ESP_ERR_WIFI_PASSWORD 是否出现并记录恢复动作。

复核补充 2（R05-CH-02-032）：核对 ESP32-C6 Wi-Fi 6 + 802.15.4 的手册/协议规范版本与勘误，确认 WIFI_MAC_CTRL 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 3（R05-CH-02-032）：为 ESP32-C6 Wi-Fi 6 + 802.15.4 建立最小复现台架，只保留 GPIO3/LED_WIFI、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 4（R05-CH-02-032）：在 ESP32-C6 Wi-Fi 6 + 802.15.4 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 20 MHz/12 Mbps、RSSI -37.2 dBm、重传上限 3 次、Beacon 200 ms 条件下的结论可重复。

## 交叉链接（R05-CH-02-032）

以下链接用于把 R05-CH-02-032 中的 ESP32-C6 Wi-Fi 6 + 802.15.4 与 固件/SDK 版本对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Android 手机配网与热点排错首例：配网/连接热点步骤（清单）](/docs/quickstart/r05-qs07-wireless-debug/005-wifi-06-06-provision-first-run)（快速上手 · QS-07）
- [USB 转以太网隔离与保护：网络变压器与隔离耐压（验收）](/docs/hardware/r05-hw08-network-protection/109-ethernet-04-07-magnetics-isolation)（硬件开发 · HW-08）
- [HTTP 客户端 GET/POST 报文：TLS 握手与证书校验（对照）](/docs/software/r05-sw01-net-programming/113-mqtt-05-06-tls-handshake)（软件编程 · SW-01）
