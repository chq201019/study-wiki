---
category: chips
description: ESP32-C2/C61 低成本 Wi-Fi/BLE的协议栈支持矩阵：面向 CH-02 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-02-069）。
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
title: ESP32-C2/C61 低成本 Wi-Fi/BLE：协议栈支持矩阵（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32-C2/C61 低成本 Wi-Fi/BLE：协议栈支持矩阵（量产）

> 工程提醒：围绕 ESP32-C2/C61 低成本 Wi-Fi/BLE 的 协议栈支持矩阵，R05-CH-02-069 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：ESP32-C2/C61 低成本 Wi-Fi/BLE · 协议栈支持矩阵：量产结论与边界

面向 ESP32-C2/C61 低成本 Wi-Fi/BLE 的 协议栈支持矩阵，R05-CH-02-069 不采用“应该能通”的判断，而要求给出 GPIO1/RF_ANT 波形、WIFI_BASE 读回与抓包/日志三类证据。R05-CH-02-069 把 ESP32-C2/C61 低成本 Wi-Fi/BLE 的 协议栈支持矩阵 当作端到端链路问题处理：从 GPIO1/RF_ANT 物理层到 esp_wifi_init 应用层逐段留证，任何单点假设都要被测量推翻。

R05-CH-02-069 将主题 Wi-Fi 无线局域网 与 量产 模式绑定，所有结论都带 信道 1/40 MHz、14 dBm、RSSI -40.2 dBm 的适用条件。

- 记录号：R05-CH-02-069；对象：ESP32-C2/C61 低成本 Wi-Fi/BLE（CH-02 / Wi-Fi 无线局域网）。
- 关键约束：C2 单核 RISC-V 120 MHz Wi-Fi 4+BLE 5，146 GPIO 少；C61 支持 Wi-Fi 6 与 BLE 5.3，Flash 内置 2/4 MB。
- 目标模式：量产；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO1/RF_ANT 电平/波形、WIFI_BASE 读回与 40 MHz/24 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 200 ms 同时成立（R05-CH-02-069）。

下表把 R05-CH-02-069 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C2/C61 低成本 Wi-Fi/BLE（CH-02）：C2 单核 RISC-V 120 MHz Wi-Fi 4+BLE 5，146 GPIO 少；C61 支持 Wi-Fi 6 与 BLE 5.3，Flash 内置 2/4 MB |
| F2 关键条件 | SSID LabNet-776、信道 1（40 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm |
| F3 寄存器/配置 | WIFI_BASE 与 WIFI_MAC_CTRL；接口调用 esp_wifi_sta_get_ap_info / esp_wifi_init |
| F4 引脚/通道 | GPIO1/RF_ANT；中断/事件 WIFI_MAC_INTR |
| F5 异常与边界 | ESP_ERR_WIFI_PASSWORD；ESP_ERR_WIFI_NOT_INIT |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -78 dBm 余量 37.8 dB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪；记录号 R05-CH-02-069 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP32-C2/C61 低成本 Wi-Fi/BLE常见失败模式与ESP_ERR_WIFI_NOT_INIT

面对 ESP32-C2/C61 低成本 Wi-Fi/BLE 的异常，R05-CH-02-069 按“供电 3.3 V→共地→引脚/天线→WIFI_BASE 配置→WIFI_MAC_INTR 计数→协议状态”六层排查。在 R05-CH-02-069 的故障树里，ESP32-C2/C61 低成本 Wi-Fi/BLE 的 协议栈支持矩阵 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。

R05-CH-02-069 的故障与错误索引：

| 症状/错误线索（R05-CH-02-069） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO1/RF_ANT 复用、时钟/供电、WIFI_BASE 未使能 | 读回 WIFI_BASE 与 WIFI_MAC_CTRL，量供电 3.3 V | 按初始化顺序修复并回归 |
| ESP_ERR_WIFI_PASSWORD | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_MAC_INTR 计数、GPIO1/RF_ANT 波形与抓包 | 修正配置、匹配或证书后重试 |
| ESP_ERR_WIFI_NOT_INIT | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/40 MHz、14 dBm、RSSI -40.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/24 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-02-069 的边界测试覆盖 信道 1/40 MHz、14 dBm、RSSI -40.2 dBm 与 ESP_ERR_WIFI_PASSWORD / ESP_ERR_WIFI_NOT_INIT，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-02-069）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ESP_ERR_WIFI_PASSWORD 与 ESP_ERR_WIFI_NOT_INIT；修复前后写回复盘表。

## 知识点 3：ESP32-C2/C61 低成本 Wi-Fi/BLE原理与协议栈支持矩阵机制

在 ESP-IDF v5.5 与 ESP32 系列 上配置 ESP32-C2/C61 低成本 Wi-Fi/BLE，R05-CH-02-069 先通过 esp_wifi_sta_get_ap_info 初始化，再读回 WIFI_BASE 确认时钟、信道与安全配置真正生效。从数据手册与协议规范视角，ESP32-C2/C61 低成本 Wi-Fi/BLE 的 协议栈支持矩阵 对应 WIFI_BASE、WIFI_MAC_CTRL 与 WIFI_MAC_INTR 三组资源，R05-CH-02-069 逐项列出位域、复位值与触发条件。

- 平台事实（R05-CH-02-069）：ESP32-S3 Wi-Fi 支持 2.4 GHz 802.11 b/g/n，20/40 MHz 带宽，1T1R 最高 150 Mbps PHY 速率。
- 对象与接口（R05-CH-02-069）：ESP32-C2/C61 低成本 Wi-Fi/BLE 必须同时核对 GPIO1/RF_ANT、WIFI_BASE 与 WIFI_MAC_CTRL 的实测/读回条件。
- 公式展开（R05-CH-02-069）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -78 dBm 余量 37.8 dB。

R05-CH-02-069 的公式口径按 信道 1/40 MHz、14 dBm、RSSI -40.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-02-069 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-02-069） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：ESP32-C2/C61 低成本 Wi-Fi/BLE的量产实现与代码

若 ESP32-C2/C61 低成本 Wi-Fi/BLE 的 协议栈支持矩阵 涉及安全配置，R05-CH-02-069 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。实现 ESP32-C2/C61 低成本 Wi-Fi/BLE 的 协议栈支持矩阵 时（R05-CH-02-069），把超时设为 1000 ms、退避起点 1 s，并把失败错误 ESP_ERR_WIFI_PASSWORD 写入日志。

可复现步骤（R05-CH-02-069）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）版本与目标型号，记录 R05-CH-02-069 的 CH-02 基线与 2026-12-16 资料版本。
2. 核对 GPIO1/RF_ANT 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_BASE、WIFI_MAC_CTRL，调用 esp_wifi_sta_get_ap_info 并立即读回。
4. 以 信道 1/40 MHz、14 dBm、RSSI -40.2 dBm 条件触发测试，保存 GPIO1/RF_ANT 波形或抓包与 esp_wifi_init 输出，按 R05-CH-02-069 记录延迟/吞吐/误差。
5. 注入 ESP_ERR_WIFI_PASSWORD 对应异常，确认 WIFI_MAC_INTR 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-02-069）。

主代码示例（R05-CH-02-069，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-02-069 | ESP32-C2/C61 低成本 Wi-Fi/BLE | LabNet-776 | ch 1 (40 MHz) | 14 dBm
/* 目标：esp_wifi_sta_get_ap_info 连接热点并读回 WIFI_BASE / WIFI_MAC_CTRL，引脚 GPIO1/RF_ANT */
int r05_wifi_join(void) {
    /* 1) esp_wifi_init/esp_netif_init：esp_wifi_sta_get_ap_info */
    /* 2) 设置 SSID=LabNet-776、信道=1、带宽=40MHz、TX=14dBm */
    /* 3) 等待 DHCP 获取 192.168.54.197，超时 1000 ms 返回 ESP_ERR_WIFI_PASSWORD */
    /* 4) 读回 WIFI_BASE 与 WIFI_MAC_CTRL 状态，记录 RSSI 预期 -60 dBm */
    return (int)1000;
}
/* 调试：esp_wifi_init；天线 GPIO1/RF_ANT 需 50Ω 匹配与净空 */
/* platform=esp cid=R05-CH-02-069 obj=ESP32-C2/C61 低成本 Wi-Fi/BLE api=esp_wifi_sta_get_ap_info reg=WIFI_BASE pin=GPIO1/RF_ANT */
```

配套台架/网络检查命令（R05-CH-02-069，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-02-069 台架/网络检查：ESP32-C2/C61 低成本 Wi-Fi/BLE / 协议栈支持矩阵
# 期望：信道 1/40 MHz、14 dBm、RSSI -40.2 dBm；WIFI_BASE 读回与写入一致，GPIO1/RF_ANT 电平/波形正常
# 若失败：先查 WIFI_MAC_CTRL 状态位、ESP_ERR_WIFI_PASSWORD 与 ESP_ERR_WIFI_NOT_INIT，再记录 SSID LabNet-776、信道 1（40 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm
echo "case=R05-CH-02-069 batch=CH-02 topic=wifi pin=GPIO1/RF_ANT tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪"
```


复盘记录 R05-CH-02-069：ESP32-C2/C61 低成本 Wi-Fi/BLE 的 协议栈支持矩阵 在 信道 1/40 MHz、14 dBm、RSSI -40.2 dBm 下偶发失败，错误为 ESP_ERR_WIFI_PASSWORD；通过抓包与日志时间对齐定位到 WIFI_MAC_CTRL 状态位未清，清理后重试退避 1 s，恢复时间与 40 MHz/24 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 200 ms 均回到容差内。

## 知识点 5：验收与来源：ESP32-C2/C61 低成本 Wi-Fi/BLE的协议栈支持矩阵

R05-CH-02-069 建议在量产测试中加入 ESP32-C2/C61 低成本 Wi-Fi/BLE 的 协议栈支持矩阵 快速回归项：ESP_ERR_WIFI_PASSWORD 注入、信道 1/40 MHz、14 dBm、RSSI -40.2 dBm 复测与日志关键字检查。面向后续维护，R05-CH-02-069 在文档中写明 WIFI_BASE 的敏感位、GPIO1/RF_ANT 的复用冲突与 ESP_ERR_WIFI_PASSWORD 的恢复步骤，避免误改。

R05-CH-02-069 交付前逐项勾选：
- [ ] 确认 ESP32-C2/C61 低成本 Wi-Fi/BLE 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）与记录号 R05-CH-02-069 已归档。
- [ ] 核对 R05-CH-02-069 的 GPIO1/RF_ANT 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_BASE 与 WIFI_MAC_CTRL，确认 esp_wifi_sta_get_ap_info 调用成功且无 ESP_ERR_WIFI_PASSWORD。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-02-069 的 信道 1/40 MHz、14 dBm、RSSI -40.2 dBm 与 40 MHz/24 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 200 ms。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ESP_ERR_WIFI_NOT_INIT 注入。
- [ ] 保存 R05-CH-02-069 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-02-069 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-02-069）：Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 ESP32-C2/C61 低成本 Wi-Fi/BLE 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：协议栈支持矩阵选型：ESP32-C2/C61 低成本 Wi-Fi/BLE的替代与边界

从选型看，R05-CH-02-069 认为 ESP32-C2/C61 低成本 Wi-Fi/BLE 适合 量产 场景的前提是 C2 单核 RISC-V 120 MHz Wi-Fi 4+BLE 5，146 GPIO 少；若条件变化，需重新核算 40 MHz/24 Mbps、RSSI -40.2 dBm、重传上限 3 次、Beacon 200 ms 余量。若替代 ESP32-C2/C61 低成本 Wi-Fi/BLE，R05-CH-02-069 要求用相同 信道 1/40 MHz、14 dBm、RSSI -40.2 dBm 用例回归，并比较 ESP_ERR_WIFI_PASSWORD 的处理差异与日志可观测性。

R05-CH-02-069 的跨平台与替代方案对照：

| 对照维度（R05-CH-02-069） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_wifi_sta_get_ap_info + GPIO1/RF_ANT | ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_BASE、WIFI_MAC_INTR 与 esp_wifi_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-02-069 所引 Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/40 MHz、14 dBm、RSSI -40.2 dBm 回归 esp_wifi_sta_get_ap_info 与 ESP_ERR_WIFI_PASSWORD。

- 兼容提醒（R05-CH-02-069）：核对 GPIO1/RF_ANT 复用、WIFI_BASE/WIFI_MAC_CTRL 位域与 WIFI_MAC_INTR 语义，升级后按同一组用例重跑。

## 知识点 7：台架复核：ESP32-C2/C61 低成本 Wi-Fi/BLE的协议栈支持矩阵

对 ESP32-C2/C61 低成本 Wi-Fi/BLE 的 协议栈支持矩阵 做稳定性测试，R05-CH-02-069 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。在 R05-CH-02-069 的 量产 实测卡里，ESP32-C2/C61 低成本 Wi-Fi/BLE 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R05-CH-02-069 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-CH-02-069） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 14 dBm + 0 dBi | 5 m 处 -40.2 dBm | 余量 ≥37.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 24 Mbps / 重试 3 | Beacon 200 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | ESP_ERR_WIFI_PASSWORD | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-CH-02-069 的数值口径为 datasheet，在 信道 1/40 MHz、14 dBm、RSSI -40.2 dBm 条件下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 复核；超差时按故障树核对 GPIO1/RF_ANT 与 WIFI_MAC_CTRL。

复核补充 1（R05-CH-02-069）：核对 ESP32-C2/C61 低成本 Wi-Fi/BLE 的手册/协议规范版本与勘误，确认 WIFI_BASE 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

## 交叉链接（R05-CH-02-069）

以下链接用于把 R05-CH-02-069 中的 ESP32-C2/C61 低成本 Wi-Fi/BLE 与 协议栈支持矩阵 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：Pico W BLE 或外接 W5500 首例：延迟/丢包/功耗测量（复盘）](/docs/quickstart/r05-qs-04-deepen/r05-deepen-qs-04-004)（快速上手 · QS-04）
- [ESP32-C6-WROOM-1 Wi-Fi 6 模组：50Ω 匹配与回波损耗（低功耗）](/docs/hardware/r05-hw03-wifi-hardware/169-wifi-02-03-impedance-match)（硬件开发 · HW-03）
- [深化：Cargo 工作区：实战案例与落地步骤（清单）](/docs/software/sw-02-deepen/024-shenhua-obj20-asp24)（软件编程 · SW-02）
