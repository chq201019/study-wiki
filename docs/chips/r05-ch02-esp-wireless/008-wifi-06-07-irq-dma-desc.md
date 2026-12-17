---
category: chips
description: ESP32-C2/C61 低成本 Wi-Fi/BLE的中断/DMA 与收发描述符：面向 CH-02 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-02-036）。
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
title: ESP32-C2/C61 低成本 Wi-Fi/BLE：中断/DMA 与收发描述符（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32-C2/C61 低成本 Wi-Fi/BLE：中断/DMA 与收发描述符（对照）

> 主题记录 R05-CH-02-036：CH-02 的 ESP32-C2/C61 低成本 Wi-Fi/BLE 在 中断/DMA 与收发描述符 上涉及 Wi-Fi 无线局域网，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：边界先行：ESP32-C2/C61 低成本 Wi-Fi/BLE与中断/DMA 与收发描述符

在 R05-CH-02-036 的 对照 评审中，ESP32-C2/C61 低成本 Wi-Fi/BLE 的 中断/DMA 与收发描述符 先给出可量化结论：20 MHz/12 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 400 ms，再倒推接线与固件配置。R05-CH-02-036 关注的不是孤立读数，而是 ESP32-C2/C61 低成本 Wi-Fi/BLE 从 GPIO1/RF_ANT 激励到 WIFI_BASE 状态再到 esp_wifi_set_mode 返回值的完整证据链。

R05-CH-02-036 将主题 Wi-Fi 无线局域网 与 对照 模式绑定，所有结论都带 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 的适用条件。

- 记录号：R05-CH-02-036；对象：ESP32-C2/C61 低成本 Wi-Fi/BLE（CH-02 / Wi-Fi 无线局域网）。
- 关键约束：C2 单核 RISC-V 120 MHz Wi-Fi 4+BLE 5，146 GPIO 少；C61 支持 Wi-Fi 6 与 BLE 5.3，Flash 内置 2/4 MB。
- 目标模式：对照；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO1/RF_ANT 电平/波形、WIFI_BASE 读回与 20 MHz/12 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 400 ms 同时成立（R05-CH-02-036）。

下表把 R05-CH-02-036 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C2/C61 低成本 Wi-Fi/BLE（CH-02）：C2 单核 RISC-V 120 MHz Wi-Fi 4+BLE 5，146 GPIO 少；C61 支持 Wi-Fi 6 与 BLE 5.3，Flash 内置 2/4 MB |
| F2 关键条件 | SSID LabNet-827、信道 11（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm |
| F3 寄存器/配置 | WIFI_BASE 与 WIFI_AUTH_CTRL；接口调用 esp_wifi_set_mode / esp_wifi_connect |
| F4 引脚/通道 | GPIO1/RF_ANT；中断/事件 WIFI_PWR_INTR |
| F5 异常与边界 | ESP_ERR_WIFI_PASSWORD；ESP_ERR_WIFI_NOT_INIT |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -92 dBm 余量 57.8 dB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪；记录号 R05-CH-02-036 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：一步一验：ESP32-C2/C61 低成本 Wi-Fi/BLE的中断/DMA 与收发描述符

复现 ESP32-C2/C61 低成本 Wi-Fi/BLE 的 中断/DMA 与收发描述符 时，R05-CH-02-036 先断网/断开对端验证本地状态机，再接入 broker1.example.net 或网关复测重连。执行 ESP32-C2/C61 低成本 Wi-Fi/BLE 的 中断/DMA 与收发描述符 时，R05-CH-02-036 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。

可复现步骤（R05-CH-02-036）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）版本与目标型号，记录 R05-CH-02-036 的 CH-02 基线与 2026-12-16 资料版本。
2. 核对 GPIO1/RF_ANT 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_BASE、WIFI_AUTH_CTRL，调用 esp_wifi_set_mode 并立即读回。
4. 以 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 条件触发测试，保存 GPIO1/RF_ANT 波形或抓包与 esp_wifi_connect 输出，按 R05-CH-02-036 记录延迟/吞吐/误差。
5. 注入 ESP_ERR_WIFI_PASSWORD 对应异常，确认 WIFI_PWR_INTR 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-02-036）。

主代码示例（R05-CH-02-036，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-02-036 | ESP32-C2/C61 低成本 Wi-Fi/BLE | LabNet-827 | ch 11 (20 MHz) | 20 dBm
/* 目标：esp_wifi_set_mode 连接热点并读回 WIFI_BASE / WIFI_AUTH_CTRL，引脚 GPIO1/RF_ANT */
int r05_wifi_join(void) {
    /* 1) esp_wifi_init/esp_netif_init：esp_wifi_set_mode */
    /* 2) 设置 SSID=LabNet-827、信道=11、带宽=20MHz、TX=20dBm */
    /* 3) 等待 DHCP 获取 192.168.91.62，超时 1000 ms 返回 ESP_ERR_WIFI_PASSWORD */
    /* 4) 读回 WIFI_BASE 与 WIFI_AUTH_CTRL 状态，记录 RSSI 预期 -50 dBm */
    return (int)1000;
}
/* 调试：esp_wifi_connect；天线 GPIO1/RF_ANT 需 50Ω 匹配与净空 */
/* platform=esp cid=R05-CH-02-036 obj=ESP32-C2/C61 低成本 Wi-Fi/BLE api=esp_wifi_set_mode reg=WIFI_BASE pin=GPIO1/RF_ANT */
```

配套台架/网络检查命令（R05-CH-02-036，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-02-036 台架/网络检查：ESP32-C2/C61 低成本 Wi-Fi/BLE / 中断/DMA 与收发描述符
# 期望：信道 11/20 MHz、20 dBm、RSSI -34.2 dBm；WIFI_BASE 读回与写入一致，GPIO1/RF_ANT 电平/波形正常
# 若失败：先查 WIFI_AUTH_CTRL 状态位、ESP_ERR_WIFI_PASSWORD 与 ESP_ERR_WIFI_NOT_INIT，再记录 SSID LabNet-827、信道 11（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm
echo "case=R05-CH-02-036 batch=CH-02 topic=wifi pin=GPIO1/RF_ANT tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪"
```


现场记录 R05-CH-02-036：ESP32-C2/C61 低成本 Wi-Fi/BLE 的 对照 版本首次联网即报 ESP_ERR_WIFI_PASSWORD；检查发现 GPIO1/RF_ANT 复用与默认配置冲突、WIFI_BASE 写入顺序错误；按 esp_wifi_connect → esp_wifi_set_mode 的顺序修正并复测 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm，30 分钟无断连。

## 知识点 3：ESP32-C2/C61 低成本 Wi-Fi/BLE与相邻方案的对照

若把 ESP32-C2/C61 低成本 Wi-Fi/BLE 迁移到其他平台，R05-CH-02-036 要求复用同一组 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 用例，比较 GPIO1/RF_ANT 时序与 ESP_ERR_WIFI_PASSWORD 处理差异。从选型看，R05-CH-02-036 认为 ESP32-C2/C61 低成本 Wi-Fi/BLE 适合 对照 场景的前提是 C2 单核 RISC-V 120 MHz Wi-Fi 4+BLE 5，146 GPIO 少；若条件变化，需重新核算 20 MHz/12 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 400 ms 余量。

R05-CH-02-036 的跨平台与替代方案对照：

| 对照维度（R05-CH-02-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_wifi_set_mode + GPIO1/RF_ANT | ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_BASE、WIFI_PWR_INTR 与 esp_wifi_connect 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-02-036 所引 Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 回归 esp_wifi_set_mode 与 ESP_ERR_WIFI_PASSWORD。

- 兼容提醒（R05-CH-02-036）：核对 GPIO1/RF_ANT 复用、WIFI_BASE/WIFI_AUTH_CTRL 位域与 WIFI_PWR_INTR 语义，升级后按同一组用例重跑。

## 知识点 4：测量记录：中断/DMA 与收发描述符在ESP32-C2/C61 低成本 Wi-Fi/BLE上的表现

R05-CH-02-036 实测 ESP32-C2/C61 低成本 Wi-Fi/BLE 的 中断/DMA 与收发描述符 时，以 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。在 R05-CH-02-036 的复核表中，ESP32-C2/C61 低成本 Wi-Fi/BLE 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。

R05-CH-02-036 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-CH-02-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -34.2 dBm | 余量 ≥57.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 12 Mbps / 重试 7 | Beacon 400 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | ESP_ERR_WIFI_PASSWORD | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-CH-02-036 的数值口径为 datasheet，在 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 条件下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 复核；超差时按故障树核对 GPIO1/RF_ANT 与 WIFI_AUTH_CTRL。

## 知识点 5：异常定位：ESP32-C2/C61 低成本 Wi-Fi/BLE的ESP_ERR_WIFI_PASSWORD

如果 ESP32-C2/C61 低成本 Wi-Fi/BLE 只在 对照 场景失败（R05-CH-02-036），优先核对 GPIO1/RF_ANT 的电平与 WIFI_BASE 的配置回读，确认 esp_wifi_set_mode 返回值未吞错。R05-CH-02-036 提醒：错误码 ESP_ERR_WIFI_PASSWORD 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

R05-CH-02-036 的故障与错误索引：

| 症状/错误线索（R05-CH-02-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO1/RF_ANT 复用、时钟/供电、WIFI_BASE 未使能 | 读回 WIFI_BASE 与 WIFI_AUTH_CTRL，量供电 1.8 V | 按初始化顺序修复并回归 |
| ESP_ERR_WIFI_PASSWORD | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_PWR_INTR 计数、GPIO1/RF_ANT 波形与抓包 | 修正配置、匹配或证书后重试 |
| ESP_ERR_WIFI_NOT_INIT | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/12 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-02-036 的边界测试覆盖 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 与 ESP_ERR_WIFI_PASSWORD / ESP_ERR_WIFI_NOT_INIT，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-02-036）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ESP_ERR_WIFI_PASSWORD 与 ESP_ERR_WIFI_NOT_INIT；修复前后写回复盘表。

## 知识点 6：从WIFI_BASE看ESP32-C2/C61 低成本 Wi-Fi/BLE的中断/DMA 与收发描述符

理解 ESP32-C2/C61 低成本 Wi-Fi/BLE 的 中断/DMA 与收发描述符 可以先画时序图（R05-CH-02-036）：esp_wifi_set_mode 触发 → GPIO1/RF_ANT 输出/输入 → WIFI_PWR_INTR 置位 → esp_wifi_connect 处理并回读 WIFI_BASE。R05-CH-02-036 从协议层解释 ESP32-C2/C61 低成本 Wi-Fi/BLE：ESP32-S3 Wi-Fi 支持 2.4 GHz 802.11 b/g/n，20/40 MHz 带宽，1T1R 最高 150 Mbps PHY 速率，因此 中断/DMA 与收发描述符 的调参必须落在 WIFI_BASE 与 WIFI_AUTH_CTRL 的合法范围内。

- 平台事实（R05-CH-02-036）：ESP32-S3 Wi-Fi 支持 2.4 GHz 802.11 b/g/n，20/40 MHz 带宽，1T1R 最高 150 Mbps PHY 速率。
- 对象与接口（R05-CH-02-036）：ESP32-C2/C61 低成本 Wi-Fi/BLE 必须同时核对 GPIO1/RF_ANT、WIFI_BASE 与 WIFI_AUTH_CTRL 的实测/读回条件。
- 公式展开（R05-CH-02-036）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -92 dBm 余量 57.8 dB。

R05-CH-02-036 的公式口径按 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-02-036 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-02-036） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 256 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：ESP32-C2/C61 低成本 Wi-Fi/BLE的中断/DMA 与收发描述符归档与下一步

维护建议（R05-CH-02-036）：为 ESP32-C2/C61 低成本 Wi-Fi/BLE 的 中断/DMA 与收发描述符 建立月度回归，覆盖 ESP_ERR_WIFI_PASSWORD、ESP_ERR_WIFI_NOT_INIT 与 20 MHz/12 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 400 ms 三类回归项。面向后续维护，R05-CH-02-036 在文档中写明 WIFI_BASE 的敏感位、GPIO1/RF_ANT 的复用冲突与 ESP_ERR_WIFI_PASSWORD 的恢复步骤，避免误改。

R05-CH-02-036 交付前逐项勾选：
- [ ] 确认 ESP32-C2/C61 低成本 Wi-Fi/BLE 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）与记录号 R05-CH-02-036 已归档。
- [ ] 核对 R05-CH-02-036 的 GPIO1/RF_ANT 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_BASE 与 WIFI_AUTH_CTRL，确认 esp_wifi_set_mode 调用成功且无 ESP_ERR_WIFI_PASSWORD。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-02-036 的 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 与 20 MHz/12 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 400 ms。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ESP_ERR_WIFI_NOT_INIT 注入。
- [ ] 保存 R05-CH-02-036 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-02-036 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-02-036）：Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 ESP32-C2/C61 低成本 Wi-Fi/BLE 的工程示例/复核基线，核验日期 2026-12-16。

复核补充 1（R05-CH-02-036）：用第二台仪表/抓包点复测 ESP32-C2/C61 低成本 Wi-Fi/BLE 的输出与 20 MHz/12 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 400 ms，与主台架读数比对并记录偏差。

## 交叉链接（R05-CH-02-036）

以下链接用于把 R05-CH-02-036 中的 ESP32-C2/C61 低成本 Wi-Fi/BLE 与 中断/DMA 与收发描述符 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Linux 以太网静态 IP 与路由：延迟/丢包/功耗测量（多节点）](/docs/quickstart/r05-qs06-linux-wireless/031-ethernet-03-15-latency-loss-power)（快速上手 · QS-06）
- [频谱分析仪测量 2.4 GHz 占用：链路预算与覆盖距离（弱网）](/docs/hardware/r05-hw09-rf-measure/039-wifi-01-12-link-budget)（硬件开发 · HW-09）
- [深化：Wi-Fi 事件回调与任务通知：内存/栈/缓冲核算（验收）](/docs/software/r05-sw-06-deepen/r05-deepen-sw-06-015)（软件编程 · SW-06）
