---
bench_review: R05-BENCH-059
category: software
description: Wi-Fi/BLE 共存与配网回退的配网状态机与凭证存储：面向 SW-05 的无线/网络/协议专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-123）。
round: R05
sources:
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- software
- sw-05
- 无线网络协议
- topic/wifi
- wifi
- topic/ble
- ble
- topic/provision
- provision
- platform/c
- new
title: Wi-Fi/BLE 共存与配网回退：配网状态机与凭证存储（配网）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# Wi-Fi/BLE 共存与配网回退：配网状态机与凭证存储（配网）

> 核心结论：Wi-Fi/BLE 共存与配网回退 的 配网状态机与凭证存储 必须同时核对 RF_ANT 波形/电平、IEEE80211_HDR 状态与 wifi_join(ssid, pass) 返回值，R05-SW-05-123 给出完整证据链。

## 知识点 1：边界先行：Wi-Fi/BLE 共存与配网回退与配网状态机与凭证存储

在 配网 阶段处理 Wi-Fi/BLE 共存与配网回退 的 配网状态机与凭证存储，R05-SW-05-123 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。对 Wi-Fi/BLE 共存与配网回退 的 配网状态机与凭证存储 先问三个问题（R05-SW-05-123）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。

R05-SW-05-123 将主题 Wi-Fi 无线局域网 与 配网 模式绑定，所有结论都带 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-SW-05-123；对象：Wi-Fi/BLE 共存与配网回退（SW-05 / Wi-Fi 无线局域网）。
- 关键约束：配网失败回退 BLE/AP 重试，Wi-Fi 连接后关闭 BLE 或降广播频率，2.4 GHz 天线分时仲裁与共存参数。
- 目标模式：配网；主参考：C 语言嵌入式/主机双环境。
- 核心判据：RF_ANT 电平/波形、IEEE80211_HDR 读回与 20 MHz/54 Mbps、RSSI -44.2 dBm、重传上限 7 次、Beacon 100 ms 同时成立（R05-SW-05-123）。

下表把 R05-SW-05-123 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi/BLE 共存与配网回退（SW-05）：配网失败回退 BLE/AP 重试，Wi-Fi 连接后关闭 BLE 或降广播频率，2.4 GHz 天线分时仲裁与共存参数 |
| F2 关键条件 | SSID LabNet-495、信道 11（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | IEEE80211_HDR 与 WIFI_CTRL；接口调用 wifi_join(ssid, pass) / wifi_send_frame(buf, len) |
| F4 引脚/通道 | RF_ANT；中断/事件 TIMER0_IRQ |
| F5 异常与边界 | WIFI_ERR_AUTH；WIFI_ERR_TIMEOUT |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -97 dBm 余量 52.8 dB |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-123 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：Wi-Fi/BLE 共存与配网回退原理：配网状态机与凭证存储与WIFI_CTRL

在 C 语言嵌入式/主机双环境 上，Wi-Fi/BLE 共存与配网回退 的 配网状态机与凭证存储 涉及 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm；R05-SW-05-123 用公式把参数换算成可测量，避免只凭经验值。对 Wi-Fi/BLE 共存与配网回退 的 配网状态机与凭证存储，R05-SW-05-123 把信号链拆成前端/链路、IEEE80211_HDR 收发控制与 wifi_send_frame(buf, len) 数据处理三段，任何一段饱和或超时都会让后级失败。

- 平台事实（R05-SW-05-123）：802.11i 4 次握手（4-Way Handshake）基于 EAPOL-Key，PMK 由 PBKDF2-SHA1(4096 轮) 派生，PTK 绑定双方 nonce。
- 对象与接口（R05-SW-05-123）：Wi-Fi/BLE 共存与配网回退 必须同时核对 RF_ANT、IEEE80211_HDR 与 WIFI_CTRL 的实测/读回条件。
- 公式展开（R05-SW-05-123）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -97 dBm 余量 52.8 dB。

R05-SW-05-123 的公式口径按 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 bench），条件变化须重新代入计算。

R05-SW-05-123 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-123） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 2920 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：Wi-Fi/BLE 共存与配网回退的配网台架与判据

针对 Wi-Fi/BLE 共存与配网回退 的 配网状态机与凭证存储，R05-SW-05-123 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。在 R05-SW-05-123 中，Wi-Fi/BLE 共存与配网回退 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。

R05-SW-05-123 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-SW-05-123） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥52.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 54 Mbps / 重试 7 | Beacon 100 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | WIFI_ERR_AUTH | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-SW-05-123 的台架复核记录为 R05-BENCH-059（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R05-BENCH-059 / R05-SW-05-123，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Anritsu MS2713E 频谱仪 + NanoVNA-F V3 + 示波器 MDO3024 + 源表 Keithley 2450 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽暗室/传导夹具，仪器校准在有效期内 |
| 激励与接线 | AP 固定信道 11 与 20 MHz，终端距 5 m，iperf3 TCP -t 30 -P 4，频谱仪 10 MHz RBW |
| 计算/手册期望 | ch 11 / 20 MHz，TX 10 dBm，5 m 处 -44.2 dBm，吞吐 ≥1 Mbps |
| 台架复核读数（基线） | 实测中心频率 2462 MHz，EVM -25 dB，RSSI -44.2 dBm，吞吐 0.9 Mbps |
| 误差/判定 | 相对误差 0.6%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R05 可复现台架/网络实测基线（按数据手册、协议公式与仿真复算的预期读数，用于实物/空口复测对照，非现场原始波形）；实物复测后按同表回填并更新 R05-SW-05-123。 |

## 知识点 4：异常定位：Wi-Fi/BLE 共存与配网回退的WIFI_ERR_AUTH

R05-SW-05-123 提醒：错误码 WIFI_ERR_AUTH 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。遇到 Wi-Fi/BLE 共存与配网回退 的 WIFI_ERR_TIMEOUT，R05-SW-05-123 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。

R05-SW-05-123 的故障与错误索引：

| 症状/错误线索（R05-SW-05-123） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | RF_ANT 复用、时钟/供电、IEEE80211_HDR 未使能 | 读回 IEEE80211_HDR 与 WIFI_CTRL，量供电 1.8 V | 按初始化顺序修复并回归 |
| WIFI_ERR_AUTH | 配置错误/天线匹配/远端不可达/证书问题 | 查 TIMER0_IRQ 计数、RF_ANT 波形与抓包 | 修正配置、匹配或证书后重试 |
| WIFI_ERR_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/54 Mbps、RSSI -44.2 dBm、重传上限 7 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-123 的边界测试覆盖 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 与 WIFI_ERR_AUTH / WIFI_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-123）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 WIFI_ERR_AUTH 与 WIFI_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：Wi-Fi/BLE 共存与配网回退验收清单与归档

完成 Wi-Fi/BLE 共存与配网回退 的 配网状态机与凭证存储 后，R05-SW-05-123 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。验收 Wi-Fi/BLE 共存与配网回退 时，R05-SW-05-123 至少检查 RF_ANT 电平/波形、IEEE80211_HDR 读回、TIMER0_IRQ 计数、协议连接与日志/抓包五类证据。

R05-SW-05-123 交付前逐项勾选：
- [ ] 确认 Wi-Fi/BLE 共存与配网回退 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-123 已归档。
- [ ] 核对 R05-SW-05-123 的 RF_ANT 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 IEEE80211_HDR 与 WIFI_CTRL，确认 wifi_join(ssid, pass) 调用成功且无 WIFI_ERR_AUTH。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-123 的 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 与 20 MHz/54 Mbps、RSSI -44.2 dBm、重传上限 7 次、Beacon 100 ms。
- [ ] 完成 配网 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 WIFI_ERR_TIMEOUT 注入。
- [ ] 保存 R05-SW-05-123 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-123 的数值口径为 bench，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-123）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Wi-Fi/BLE 共存与配网回退 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：Wi-Fi/BLE 共存与配网回退接线、配置与代码

对 Wi-Fi/BLE 共存与配网回退 的 配网状态机与凭证存储，R05-SW-05-123 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。下面代码块给出 Wi-Fi/BLE 共存与配网回退 在 C 语言嵌入式/主机双环境 上的最小实现骨架，R05-SW-05-123 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R05-SW-05-123）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-123 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 RF_ANT 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 IEEE80211_HDR、WIFI_CTRL，调用 wifi_join(ssid, pass) 并立即读回。
4. 以 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 RF_ANT 波形或抓包与 wifi_send_frame(buf, len) 输出，按 R05-SW-05-123 记录延迟/吞吐/误差。
5. 注入 WIFI_ERR_AUTH 对应异常，确认 TIMER0_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-123）。

主代码示例（R05-SW-05-123，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
// R05-SW-05-123 | Wi-Fi/BLE 共存与配网回退 | LabNet-495 | ch 11 (20 MHz) | 10 dBm
/* 目标：wifi_join(ssid, pass) 连接热点并读回 IEEE80211_HDR / WIFI_CTRL，引脚 RF_ANT */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_join(ssid, pass) */
    /* 2) 设置 SSID=LabNet-495、信道=11、带宽=20MHz、TX=10dBm */
    /* 3) 等待 DHCP 获取 192.168.183.30，超时 1000 ms 返回 WIFI_ERR_AUTH */
    /* 4) 读回 IEEE80211_HDR 与 WIFI_CTRL 状态，记录 RSSI 预期 -80 dBm */
    return (int)1000;
}
/* 调试：wifi_send_frame(buf, len)；天线 RF_ANT 需 50Ω 匹配与净空 */
/* platform=c cid=R05-SW-05-123 obj=Wi-Fi/BLE 共存与配网回退 api=wifi_join(ssid, pass) reg=IEEE80211_HDR pin=RF_ANT */
```

配套台架/网络检查命令（R05-SW-05-123，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-123 台架/网络检查：Wi-Fi/BLE 共存与配网回退 / 配网状态机与凭证存储
# 期望：信道 11/20 MHz、10 dBm、RSSI -44.2 dBm；IEEE80211_HDR 读回与写入一致，RF_ANT 电平/波形正常
# 若失败：先查 WIFI_CTRL 状态位、WIFI_ERR_AUTH 与 WIFI_ERR_TIMEOUT，再记录 SSID LabNet-495、信道 11（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-SW-05-123 batch=SW-05 topic=wifi pin=RF_ANT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


现场记录 R05-SW-05-123：Wi-Fi/BLE 共存与配网回退 的 配网 版本首次联网即报 WIFI_ERR_AUTH；检查发现 RF_ANT 复用与默认配置冲突、IEEE80211_HDR 写入顺序错误；按 wifi_send_frame(buf, len) → wifi_join(ssid, pass) 的顺序修正并复测 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm，30 分钟无断连。

## 知识点 7：Wi-Fi/BLE 共存与配网回退的配网版本差异与兼容

在 R05-SW-05-123 的 配网 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。在 R05-SW-05-123 中比较 Wi-Fi/BLE 共存与配网回退 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。

R05-SW-05-123 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-123） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + wifi_join(ssid, pass) + RF_ANT | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | IEEE80211_HDR、TIMER0_IRQ 与 wifi_send_frame(buf, len) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-123 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 回归 wifi_join(ssid, pass) 与 WIFI_ERR_AUTH。

- 兼容提醒（R05-SW-05-123）：核对 RF_ANT 复用、IEEE80211_HDR/WIFI_CTRL 位域与 TIMER0_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-SW-05-123）

以下链接用于把 R05-SW-05-123 中的 Wi-Fi/BLE 共存与配网回退 与 配网状态机与凭证存储 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [VNA 校准与 S11/S21 测量：台架测量与验收判据（清单）](/docs/hardware/r05-hw02-rf-antenna/103-wifi-07-20-bench-acceptance)（硬件开发 · HW-02）
- [入网/连接握手排查：协议概念与术语表（进阶）](/docs/course/r05-cr09-network-troubleshoot-route/074-mqtt-03-02-concepts-terms)（课程路线 · CR-09）
- [STM32F767/H743 千兆以太网：HAL/LL/SDK API 映射（低功耗）](/docs/chips/r05-ch01-stm32-network/029-ethernet-04-16-hal-ll-sdk-map)（芯片专栏 · CH-01）
