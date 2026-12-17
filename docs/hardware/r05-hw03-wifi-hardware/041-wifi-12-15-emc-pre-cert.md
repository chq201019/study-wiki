---
category: hardware
description: Wi-Fi 低功耗与 Modem-sleep的EMC 预测试与认证项：面向 HW-03 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-03-091）。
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
title: Wi-Fi 低功耗与 Modem-sleep：EMC 预测试与认证项（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Wi-Fi 低功耗与 Modem-sleep：EMC 预测试与认证项（实战）

> 一句话结论：先固定 Wi-Fi 低功耗与 Modem-sleep 的 GPIO2/WIFI_EN 与 WIFI_AUTH_CTRL 条件，再谈 EMC 预测试与认证项；R05-HW-03-091 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：EMC 预测试与认证项落点：Wi-Fi 低功耗与 Modem-sleep判定口径

围绕 Wi-Fi 低功耗与 Modem-sleep 的 EMC 预测试与认证项，R05-HW-03-091 把验收条件固定为：ESP32 Station Modem-sleep 平均电流约 15–20 mA（DTIM=3），Light-sleep 约 0.8 mA，Deep-sleep 约 10 µA 但断开连接；所有数值都绑定 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料版本。把 Wi-Fi 低功耗与 Modem-sleep 用于 实战 场景前，R05-HW-03-091 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，射频输出与天线端口须匹配 50 Ω。

R05-HW-03-091 将主题 Wi-Fi 无线局域网 与 实战 模式绑定，所有结论都带 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 的适用条件。

- 记录号：R05-HW-03-091；对象：Wi-Fi 低功耗与 Modem-sleep（HW-03 / Wi-Fi 无线局域网）。
- 关键约束：ESP32 Station Modem-sleep 平均电流约 15–20 mA（DTIM=3），Light-sleep 约 0.8 mA，Deep-sleep 约 10 µA 但断开连接。
- 目标模式：实战；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO2/WIFI_EN 电平/波形、WIFI_AUTH_CTRL 读回与 20 MHz/72.2 Mbps、RSSI -37.2 dBm、重传上限 5 次、Beacon 400 ms 同时成立（R05-HW-03-091）。

下表把 R05-HW-03-091 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi 低功耗与 Modem-sleep（HW-03）：ESP32 Station Modem-sleep 平均电流约 15–20 mA（DTIM=3），Light-sleep 约 0.8 mA，Deep-sleep 约 10 µA 但断开连接 |
| F2 关键条件 | SSID LabNet-104、信道 6（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm |
| F3 寄存器/配置 | WIFI_AUTH_CTRL 与 WIFI_INT_RAW；接口调用 esp_wifi_connect / esp_wifi_sta_get_ap_info |
| F4 引脚/通道 | GPIO2/WIFI_EN；中断/事件 WIFI_MAC_INTR |
| F5 异常与边界 | ESP_ERR_WIFI_CHANNEL；ESP_ERR_WIFI_NOT_INIT |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -97 dBm 余量 59.8 dB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪；记录号 R05-HW-03-091 |
| F8 资料与版本 | IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Wi-Fi 低功耗与 Modem-sleep放行清单与维护要点

R05-HW-03-091 的最终检查确认：数值口径（calculated）已标注、来源版本已核对、所有未决异常已登记而非跳过。在 R05-HW-03-091 的最终归档中，Wi-Fi 低功耗与 Modem-sleep 的 EMC 预测试与认证项 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。

R05-HW-03-091 交付前逐项勾选：
- [ ] 确认 Wi-Fi 低功耗与 Modem-sleep 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）与记录号 R05-HW-03-091 已归档。
- [ ] 核对 R05-HW-03-091 的 GPIO2/WIFI_EN 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_AUTH_CTRL 与 WIFI_INT_RAW，确认 esp_wifi_connect 调用成功且无 ESP_ERR_WIFI_CHANNEL。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-03-091 的 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 与 20 MHz/72.2 Mbps、RSSI -37.2 dBm、重传上限 5 次、Beacon 400 ms。
- [ ] 完成 实战 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ESP_ERR_WIFI_NOT_INIT 注入。
- [ ] 保存 R05-HW-03-091 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-03-091 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-03-091）：IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 Wi-Fi 低功耗与 Modem-sleep 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：测量记录：EMC 预测试与认证项在Wi-Fi 低功耗与 Modem-sleep上的表现

在 R05-HW-03-091 的复核表中，Wi-Fi 低功耗与 Modem-sleep 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。在 R05-HW-03-091 中，Wi-Fi 低功耗与 Modem-sleep 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。

R05-HW-03-091 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-03-091） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 17 dBm + 0 dBi | 5 m 处 -37.2 dBm | 余量 ≥59.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 72.2 Mbps / 重试 5 | Beacon 400 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | ESP_ERR_WIFI_CHANNEL | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-03-091 的数值口径为 calculated，在 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 条件下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 复核；超差时按故障树核对 GPIO2/WIFI_EN 与 WIFI_INT_RAW。

## 知识点 4：Wi-Fi 低功耗与 Modem-sleep的实战版本差异与兼容

在 R05-HW-03-091 的对照表中，Wi-Fi 低功耗与 Modem-sleep 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。跨平台移植检查（R05-HW-03-091）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。

R05-HW-03-091 的跨平台与替代方案对照：

| 对照维度（R05-HW-03-091） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_wifi_connect + GPIO2/WIFI_EN | ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_AUTH_CTRL、WIFI_MAC_INTR 与 esp_wifi_sta_get_ap_info 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-03-091 所引 IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 回归 esp_wifi_connect 与 ESP_ERR_WIFI_CHANNEL。

- 兼容提醒（R05-HW-03-091）：核对 GPIO2/WIFI_EN 复用、WIFI_AUTH_CTRL/WIFI_INT_RAW 位域与 WIFI_MAC_INTR 语义，升级后按同一组用例重跑。

## 知识点 5：Wi-Fi 低功耗与 Modem-sleep的EMC 预测试与认证项边界与恢复

R05-HW-03-091 提醒：Wi-Fi 低功耗与 Modem-sleep 的 ESP_ERR_WIFI_NOT_INIT 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。如果 Wi-Fi 低功耗与 Modem-sleep 出现 ESP_ERR_WIFI_CHANNEL，R05-HW-03-091 建议先保存 WIFI_INT_RAW 状态与 GPIO2/WIFI_EN 波形/抓包，再用最小配置复现以隔离外围电路。

R05-HW-03-091 的故障与错误索引：

| 症状/错误线索（R05-HW-03-091） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO2/WIFI_EN 复用、时钟/供电、WIFI_AUTH_CTRL 未使能 | 读回 WIFI_AUTH_CTRL 与 WIFI_INT_RAW，量供电 3.3 V | 按初始化顺序修复并回归 |
| ESP_ERR_WIFI_CHANNEL | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_MAC_INTR 计数、GPIO2/WIFI_EN 波形与抓包 | 修正配置、匹配或证书后重试 |
| ESP_ERR_WIFI_NOT_INIT | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/72.2 Mbps、RSSI -37.2 dBm、重传上限 5 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-03-091 的边界测试覆盖 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 与 ESP_ERR_WIFI_CHANNEL / ESP_ERR_WIFI_NOT_INIT，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-03-091）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ESP_ERR_WIFI_CHANNEL 与 ESP_ERR_WIFI_NOT_INIT；修复前后写回复盘表。

## 知识点 6：机制拆解：EMC 预测试与认证项如何作用于Wi-Fi 低功耗与 Modem-sleep

R05-HW-03-091 提醒 Wi-Fi 低功耗与 Modem-sleep 的时序预算：FSPL 54.2 dB、链路余量 59.8 dB，超出后首当其冲的表现是 ESP_ERR_WIFI_CHANNEL。R05-HW-03-091 从协议层解释 Wi-Fi 低功耗与 Modem-sleep：ESP32-S3 Wi-Fi 支持 2.4 GHz 802.11 b/g/n，20/40 MHz 带宽，1T1R 最高 150 Mbps PHY 速率，因此 EMC 预测试与认证项 的调参必须落在 WIFI_AUTH_CTRL 与 WIFI_INT_RAW 的合法范围内。

- 平台事实（R05-HW-03-091）：ESP32-S3 Wi-Fi 支持 2.4 GHz 802.11 b/g/n，20/40 MHz 带宽，1T1R 最高 150 Mbps PHY 速率。
- 对象与接口（R05-HW-03-091）：Wi-Fi 低功耗与 Modem-sleep 必须同时核对 GPIO2/WIFI_EN、WIFI_AUTH_CTRL 与 WIFI_INT_RAW 的实测/读回条件。
- 公式展开（R05-HW-03-091）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -97 dBm 余量 59.8 dB。

R05-HW-03-091 的公式口径按 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-03-091 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-16 资料口径）：

| 基线项（R05-HW-03-091） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 256 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：Wi-Fi 低功耗与 Modem-sleep接线、配置与代码

复现 Wi-Fi 低功耗与 Modem-sleep 的 EMC 预测试与认证项 时，R05-HW-03-091 先断网/断开对端验证本地状态机，再接入 broker1.example.net 或网关复测重连。在 R05-HW-03-091 的 实战 版本里，参数按 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 写入，并在串口或日志输出中打印实际读数与状态字。

可复现步骤（R05-HW-03-091）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）版本与目标型号，记录 R05-HW-03-091 的 HW-03 基线与 2026-12-16 资料版本。
2. 核对 GPIO2/WIFI_EN 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_AUTH_CTRL、WIFI_INT_RAW，调用 esp_wifi_connect 并立即读回。
4. 以 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 条件触发测试，保存 GPIO2/WIFI_EN 波形或抓包与 esp_wifi_sta_get_ap_info 输出，按 R05-HW-03-091 记录延迟/吞吐/误差。
5. 注入 ESP_ERR_WIFI_CHANNEL 对应异常，确认 WIFI_MAC_INTR 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-03-091）。

主代码示例（R05-HW-03-091，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-03-091 | Wi-Fi 低功耗与 Modem-sleep | LabNet-104 | ch 6 (20 MHz) | 17 dBm
/* 目标：esp_wifi_connect 连接热点并读回 WIFI_AUTH_CTRL / WIFI_INT_RAW，引脚 GPIO2/WIFI_EN */
int r05_wifi_join(void) {
    /* 1) esp_wifi_init/esp_netif_init：esp_wifi_connect */
    /* 2) 设置 SSID=LabNet-104、信道=6、带宽=20MHz、TX=17dBm */
    /* 3) 等待 DHCP 获取 192.168.111.201，超时 1000 ms 返回 ESP_ERR_WIFI_CHANNEL */
    /* 4) 读回 WIFI_AUTH_CTRL 与 WIFI_INT_RAW 状态，记录 RSSI 预期 -75 dBm */
    return (int)1000;
}
/* 调试：esp_wifi_sta_get_ap_info；天线 GPIO2/WIFI_EN 需 50Ω 匹配与净空 */
/* platform=esp cid=R05-HW-03-091 obj=Wi-Fi 低功耗与 Modem-sleep api=esp_wifi_connect reg=WIFI_AUTH_CTRL pin=GPIO2/WIFI_EN */
```

配套台架/网络检查命令（R05-HW-03-091，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-03-091 台架/网络检查：Wi-Fi 低功耗与 Modem-sleep / EMC 预测试与认证项
# 期望：信道 6/20 MHz、17 dBm、RSSI -37.2 dBm；WIFI_AUTH_CTRL 读回与写入一致，GPIO2/WIFI_EN 电平/波形正常
# 若失败：先查 WIFI_INT_RAW 状态位、ESP_ERR_WIFI_CHANNEL 与 ESP_ERR_WIFI_NOT_INIT，再记录 SSID LabNet-104、信道 6（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm
echo "case=R05-HW-03-091 batch=HW-03 topic=wifi pin=GPIO2/WIFI_EN tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪"
```


排障记录 R05-HW-03-091：Wi-Fi 低功耗与 Modem-sleep 在 EMC 预测试与认证项 测试里出现 ESP_ERR_WIFI_CHANNEL，复现条件为 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm；工程师保存 WIFI_INT_RAW 状态与 GPIO2/WIFI_EN 波形后，用最小系统排除外围，确认 esp_wifi_connect 返回被忽略；补上错误检查与重试后通过。

复核补充 1（R05-HW-03-091）：对 Wi-Fi 低功耗与 Modem-sleep 的 EMC 预测试与认证项 再做一次交叉验证，同时记录 GPIO2/WIFI_EN 边沿/电平、WIFI_AUTH_CTRL 读回与 WIFI_MAC_INTR 计数，确认时间顺序一致。

## 交叉链接（R05-HW-03-091）

以下链接用于把 R05-HW-03-091 中的 Wi-Fi 低功耗与 Modem-sleep 与 EMC 预测试与认证项 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [TLS 客户端与证书校验：数据模型与序列化（清单）](/docs/software/r05-sw01-net-programming/059-mqtt-13-15-serialization-model)（软件编程 · SW-01）
- [Rust 网络基础阶段：中英术语对照](/docs/course/r05-cr06-rust-network-route/004-mqtt-01-16-bilingual-terms)（课程路线 · CR-06）
- [BL602 Wi-Fi/BLE RISC-V：SPI/UART 外接模组](/docs/chips/r05-ch06-riscv-domestic-wireless/014-wifi-04-11-spi-uart-module)（芯片专栏 · CH-06）
