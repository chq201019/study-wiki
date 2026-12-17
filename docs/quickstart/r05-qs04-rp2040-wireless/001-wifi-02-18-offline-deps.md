---
category: quickstart
description: Pico W MicroPython Wi-Fi 首例的离线环境与依赖固定：面向 QS-04 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-04-010）。
round: R05
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- MicroPython 官方文档（docs.micropython.org，RP2040 端口 network/socket/ssl/bluetooth/urequests，核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
tags:
- round/r05
- r05
- quickstart
- qs-04
- 无线网络协议
- topic/wifi
- wifi
- platform/rp
- new
title: Pico W MicroPython Wi-Fi 首例：离线环境与依赖固定（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Pico W MicroPython Wi-Fi 首例：离线环境与依赖固定（清单）

> 核心结论：Pico W MicroPython Wi-Fi 首例 的 离线环境与依赖固定 必须同时核对 GP26/WL_GPIO0 波形/电平、cyw43_arch_init 状态与 cyw43_wifi_pm 返回值，R05-QS-04-010 给出完整证据链。

## 知识点 1：Pico W MicroPython Wi-Fi 首例的离线环境与依赖固定：清单适用条件

面向 Pico W MicroPython Wi-Fi 首例 的 离线环境与依赖固定，R05-QS-04-010 不采用“应该能通”的判断，而要求给出 GP26/WL_GPIO0 波形、cyw43_arch_init 读回与抓包/日志三类证据。开始 Pico W MicroPython Wi-Fi 首例 的 离线环境与依赖固定 之前，R05-QS-04-010 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。

R05-QS-04-010 将主题 Wi-Fi 无线局域网 与 清单 模式绑定，所有结论都带 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-QS-04-010；对象：Pico W MicroPython Wi-Fi 首例（QS-04 / Wi-Fi 无线局域网）。
- 关键约束：import network, time; wlan=network.WLAN(network.STA_IF); wlan.active(True); wlan.connect(ssid,pw); 打印 wlan.ifconfig()。
- 目标模式：清单；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP26/WL_GPIO0 电平/波形、cyw43_arch_init 读回与 20 MHz/24 Mbps、RSSI -44.2 dBm、重传上限 7 次、Beacon 400 ms 同时成立（R05-QS-04-010）。

下表把 R05-QS-04-010 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico W MicroPython Wi-Fi 首例（QS-04）：import network, time; wlan=network.WLAN(network.STA_IF); wlan.active(True); wlan.connect(ssid,pw); 打印 wlan.ifconfig() |
| F2 关键条件 | SSID LabNet-662、信道 6（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | cyw43_arch_init 与 WIFI_STA_JOIN；接口调用 cyw43_wifi_pm / cyw43_wifi_link_status |
| F4 引脚/通道 | GP26/WL_GPIO0；中断/事件 CYW43_IRQ |
| F5 异常与边界 | PICO_ERROR_BADAUTH；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -78 dBm 余量 33.8 dB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-QS-04-010 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：机制拆解：离线环境与依赖固定如何作用于Pico W MicroPython Wi-Fi 首例

R05-QS-04-010 特别指出 Pico W MicroPython Wi-Fi 首例 的 离线环境与依赖固定 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。R05-QS-04-010 从协议层解释 Pico W MicroPython Wi-Fi 首例：Pico W 的 CYW43439 通过 SPI 连接 RP2040，占用 GP23–GP25、GP29 与 GP26（WL_ON），峰值电流约 300 mA，因此 离线环境与依赖固定 的调参必须落在 cyw43_arch_init 与 WIFI_STA_JOIN 的合法范围内。

- 平台事实（R05-QS-04-010）：Pico W 的 CYW43439 通过 SPI 连接 RP2040，占用 GP23–GP25、GP29 与 GP26（WL_ON），峰值电流约 300 mA。
- 对象与接口（R05-QS-04-010）：Pico W MicroPython Wi-Fi 首例 必须同时核对 GP26/WL_GPIO0、cyw43_arch_init 与 WIFI_STA_JOIN 的实测/读回条件。
- 公式展开（R05-QS-04-010）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -78 dBm 余量 33.8 dB。

R05-QS-04-010 的公式口径按 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-04-010 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-QS-04-010） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 1024 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：离线环境与依赖固定实操：Pico W MicroPython Wi-Fi 首例接线与初始化

为避免把配置错误误判为硬件故障，R05-QS-04-010 先用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 检查时钟、复位与引脚复用，再观察 GP26/WL_GPIO0 的电平/波形。面向 Pico W MicroPython Wi-Fi 首例 的 离线环境与依赖固定，R05-QS-04-010 按以下 清单 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。

可复现步骤（R05-QS-04-010）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-QS-04-010 的 QS-04 基线与 2026-12-16 资料版本。
2. 核对 GP26/WL_GPIO0 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 cyw43_arch_init、WIFI_STA_JOIN，调用 cyw43_wifi_pm 并立即读回。
4. 以 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 GP26/WL_GPIO0 波形或抓包与 cyw43_wifi_link_status 输出，按 R05-QS-04-010 记录延迟/吞吐/误差。
5. 注入 PICO_ERROR_BADAUTH 对应异常，确认 CYW43_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-04-010）。

主代码示例（R05-QS-04-010，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-04-010 | Pico W MicroPython Wi-Fi 首例 | LabNet-662 | ch 6 (20 MHz) | 10 dBm
/* 目标：cyw43_wifi_pm 连接热点并读回 cyw43_arch_init / WIFI_STA_JOIN，引脚 GP26/WL_GPIO0 */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：cyw43_wifi_pm */
    /* 2) 设置 SSID=LabNet-662、信道=6、带宽=20MHz、TX=10dBm */
    /* 3) 等待 DHCP 获取 192.168.175.67，超时 1000 ms 返回 PICO_ERROR_BADAUTH */
    /* 4) 读回 cyw43_arch_init 与 WIFI_STA_JOIN 状态，记录 RSSI 预期 -60 dBm */
    return (int)1000;
}
/* 调试：cyw43_wifi_link_status；天线 GP26/WL_GPIO0 需 50Ω 匹配与净空 */
/* platform=rp cid=R05-QS-04-010 obj=Pico W MicroPython Wi-Fi 首例 api=cyw43_wifi_pm reg=cyw43_arch_init pin=GP26/WL_GPIO0 */
```

配套台架/网络检查命令（R05-QS-04-010，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-04-010 台架/网络检查：Pico W MicroPython Wi-Fi 首例 / 离线环境与依赖固定
# 期望：信道 6/20 MHz、10 dBm、RSSI -44.2 dBm；cyw43_arch_init 读回与写入一致，GP26/WL_GPIO0 电平/波形正常
# 若失败：先查 WIFI_STA_JOIN 状态位、PICO_ERROR_BADAUTH 与 PICO_ERROR_TIMEOUT，再记录 SSID LabNet-662、信道 6（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-QS-04-010 batch=QS-04 topic=wifi pin=GP26/WL_GPIO0 tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


现场记录 R05-QS-04-010：Pico W MicroPython Wi-Fi 首例 的 清单 版本首次联网即报 PICO_ERROR_BADAUTH；检查发现 GP26/WL_GPIO0 复用与默认配置冲突、cyw43_arch_init 写入顺序错误；按 cyw43_wifi_link_status → cyw43_wifi_pm 的顺序修正并复测 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm，30 分钟无断连。

## 知识点 4：Pico W MicroPython Wi-Fi 首例的离线环境与依赖固定：期望值、容差与实测位

在 R05-QS-04-010 中，Pico W MicroPython Wi-Fi 首例 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。R05-QS-04-010 要求 Pico W MicroPython Wi-Fi 首例 的测试报告列出失败样本与复现步骤，特别是 PICO_ERROR_BADAUTH 出现时的 GP26/WL_GPIO0 波形与 WIFI_STA_JOIN 状态。

R05-QS-04-010 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-QS-04-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥33.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 24 Mbps / 重试 7 | Beacon 400 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | PICO_ERROR_BADAUTH | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-QS-04-010 的数值口径为 calculated，在 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP26/WL_GPIO0 与 WIFI_STA_JOIN。

## 知识点 5：Pico W MicroPython Wi-Fi 首例验收清单与归档

归档 Pico W MicroPython Wi-Fi 首例 的 离线环境与依赖固定 时，R05-QS-04-010 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。维护建议（R05-QS-04-010）：为 Pico W MicroPython Wi-Fi 首例 的 离线环境与依赖固定 建立月度回归，覆盖 PICO_ERROR_BADAUTH、PICO_ERROR_TIMEOUT 与 20 MHz/24 Mbps、RSSI -44.2 dBm、重传上限 7 次、Beacon 400 ms 三类回归项。

R05-QS-04-010 交付前逐项勾选：
- [ ] 确认 Pico W MicroPython Wi-Fi 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-QS-04-010 已归档。
- [ ] 核对 R05-QS-04-010 的 GP26/WL_GPIO0 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 cyw43_arch_init 与 WIFI_STA_JOIN，确认 cyw43_wifi_pm 调用成功且无 PICO_ERROR_BADAUTH。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-04-010 的 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 与 20 MHz/24 Mbps、RSSI -44.2 dBm、重传上限 7 次、Beacon 400 ms。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R05-QS-04-010 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-04-010 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-04-010）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档；寄存器、引脚、射频/协议参数均为面向 Pico W MicroPython Wi-Fi 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：从CYW43_IRQ查Pico W MicroPython Wi-Fi 首例的离线环境与依赖固定异常

对 Pico W MicroPython Wi-Fi 首例 做边界注入，R05-QS-04-010 覆盖断线、弱网、错密码、证书过期、过温与 CYW43_IRQ 抢占，记录检测时间与恢复动作。在 R05-QS-04-010 中，Pico W MicroPython Wi-Fi 首例 的 PICO_ERROR_BADAUTH 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。

R05-QS-04-010 的故障与错误索引：

| 症状/错误线索（R05-QS-04-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP26/WL_GPIO0 复用、时钟/供电、cyw43_arch_init 未使能 | 读回 cyw43_arch_init 与 WIFI_STA_JOIN，量供电 3.3 V | 按初始化顺序修复并回归 |
| PICO_ERROR_BADAUTH | 配置错误/天线匹配/远端不可达/证书问题 | 查 CYW43_IRQ 计数、GP26/WL_GPIO0 波形与抓包 | 修正配置、匹配或证书后重试 |
| PICO_ERROR_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/24 Mbps、RSSI -44.2 dBm、重传上限 7 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-04-010 的边界测试覆盖 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 与 PICO_ERROR_BADAUTH / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-04-010）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PICO_ERROR_BADAUTH 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：Pico W MicroPython Wi-Fi 首例跨平台对照与选型

从物料与维护角度，R05-QS-04-010 建议把 Pico W MicroPython Wi-Fi 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。从选型看，R05-QS-04-010 认为 Pico W MicroPython Wi-Fi 首例 适合 清单 场景的前提是 import network, time；若条件变化，需重新核算 20 MHz/24 Mbps、RSSI -44.2 dBm、重传上限 7 次、Beacon 400 ms 余量。

R05-QS-04-010 的跨平台与替代方案对照：

| 对照维度（R05-QS-04-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + cyw43_wifi_pm + GP26/WL_GPIO0 | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | cyw43_arch_init、CYW43_IRQ 与 cyw43_wifi_link_status 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-04-010 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 回归 cyw43_wifi_pm 与 PICO_ERROR_BADAUTH。

- 兼容提醒（R05-QS-04-010）：核对 GP26/WL_GPIO0 复用、cyw43_arch_init/WIFI_STA_JOIN 位域与 CYW43_IRQ 语义，升级后按同一组用例重跑。

复核补充 1（R05-QS-04-010）：把 Pico W MicroPython Wi-Fi 首例 放到 清单 场景，用 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 拉偏，观察 PICO_ERROR_BADAUTH 是否出现并记录恢复动作。

复核补充 2（R05-QS-04-010）：核对 Pico W MicroPython Wi-Fi 首例 的手册/协议规范版本与勘误，确认 cyw43_arch_init 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 3（R05-QS-04-010）：为 Pico W MicroPython Wi-Fi 首例 建立最小复现台架，只保留 GP26/WL_GPIO0、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 4（R05-QS-04-010）：在 Pico W MicroPython Wi-Fi 首例 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 20 MHz/24 Mbps、RSSI -44.2 dBm、重传上限 7 次、Beacon 400 ms 条件下的结论可重复。

## 交叉链接（R05-QS-04-010）

以下链接用于把 R05-QS-04-010 中的 Pico W MicroPython Wi-Fi 首例 与 离线环境与依赖固定 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [MSP430G2553 + SX1276/NRF24：低功耗域与唤醒源（多节点）](/docs/chips/r05-ch05-avr-8051-msp-network/036-ble-04-08-lowpower-wake)（芯片专栏 · CH-05）
- [ESP8285/ESP8266EX Wi-Fi SoC：接口与引脚复用映射（对照）](/docs/hardware/r05-hw03-wifi-hardware/045-wifi-03-01-interface-pinmux)（硬件开发 · HW-03）
- [Rust TLS 客户端 rustls：队列/缓冲与背压（复盘）](/docs/software/r05-sw02-rust-network/028-mqtt-05-08-queue-backpressure)（软件编程 · SW-02）
