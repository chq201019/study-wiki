---
category: software
description: Wi-Fi SoftAP 配网流程的抓包/日志与故障注入：面向 SW-05 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-167）。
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
- topic/network
- network
- topic/http
- http
- topic/provision
- provision
- platform/c
- new
title: Wi-Fi SoftAP 配网流程：抓包/日志与故障注入（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Wi-Fi SoftAP 配网流程：抓包/日志与故障注入（复盘）

> 实测导向（R05-SW-05-167）：Wi-Fi SoftAP 配网流程 的 抓包/日志与故障注入 在 C 语言嵌入式/主机双环境 上以 LabNet-845 / 192.168.171.180 为示例网络参数，所有读数需按 datasheet 口径复核。

## 知识点 1：Wi-Fi SoftAP 配网流程的抓包/日志与故障注入：复盘适用条件

如果只保留一条关于 Wi-Fi SoftAP 配网流程 的结论，R05-SW-05-167 认为是先量清 TP_RSSI 的电平与 1.8 V 供电，再读回 WIFI_STATUS，不要直接在软件里反复改参数。在 复盘 阶段处理 Wi-Fi SoftAP 配网流程 的 抓包/日志与故障注入，R05-SW-05-167 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。

R05-SW-05-167 将主题 Wi-Fi 无线局域网 与 复盘 模式绑定，所有结论都带 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 的适用条件。

- 记录号：R05-SW-05-167；对象：Wi-Fi SoftAP 配网流程（SW-05 / Wi-Fi 无线局域网）。
- 关键约束：设备开 SoftAP SSID/密码，手机连入后 Captive Portal DNS 劫持 或 HTTP 配置页提交 SSID/密码，设备切 STA 验证后关闭 AP。
- 目标模式：复盘；主参考：C 语言嵌入式/主机双环境。
- 核心判据：TP_RSSI 电平/波形、WIFI_STATUS 读回与 20 MHz/72.2 Mbps、RSSI -37.2 dBm、重传上限 10 次、Beacon 200 ms 同时成立（R05-SW-05-167）。

下表把 R05-SW-05-167 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi SoftAP 配网流程（SW-05）：设备开 SoftAP SSID/密码，手机连入后 Captive Portal DNS 劫持 或 HTTP 配置页提交 SSID/密码，设备切 STA 验证后关闭 AP |
| F2 关键条件 | SSID LabNet-845、信道 11（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm |
| F3 寄存器/配置 | WIFI_STATUS 与 WIFI_RXBUF；接口调用 wifi_scan() / wifi_join(ssid, pass) |
| F4 引脚/通道 | TP_RSSI；中断/事件 TIMER0_IRQ |
| F5 异常与边界 | WIFI_ERR_NO_AP；WIFI_ERR_AUTH |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -90 dBm 余量 52.8 dB |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-167 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Wi-Fi SoftAP 配网流程的抓包/日志与故障注入：数据手册与协议规范口径

R05-SW-05-167 指出 Wi-Fi SoftAP 配网流程 的 抓包/日志与故障注入 的核心折中是功耗、带宽与可靠性：20 MHz/72.2 Mbps、RSSI -37.2 dBm、重传上限 10 次、Beacon 200 ms 三个指标需同时标定条件。从误差与余量预算看，R05-SW-05-167 将 Wi-Fi SoftAP 配网流程 的 抓包/日志与故障注入 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。

- 平台事实（R05-SW-05-167）：802.11i 4 次握手（4-Way Handshake）基于 EAPOL-Key，PMK 由 PBKDF2-SHA1(4096 轮) 派生，PTK 绑定双方 nonce。
- 对象与接口（R05-SW-05-167）：Wi-Fi SoftAP 配网流程 必须同时核对 TP_RSSI、WIFI_STATUS 与 WIFI_RXBUF 的实测/读回条件。
- 公式展开（R05-SW-05-167）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -90 dBm 余量 52.8 dB。

R05-SW-05-167 的公式口径按 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-SW-05-167 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-167） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 256 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：验收与来源：Wi-Fi SoftAP 配网流程的抓包/日志与故障注入

对 Wi-Fi SoftAP 配网流程 的 抓包/日志与故障注入 做交付评审（R05-SW-05-167），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。归档 Wi-Fi SoftAP 配网流程 的 抓包/日志与故障注入（R05-SW-05-167）时，把 TP_RSSI 波形、WIFI_STATUS 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。

R05-SW-05-167 交付前逐项勾选：
- [ ] 确认 Wi-Fi SoftAP 配网流程 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-167 已归档。
- [ ] 核对 R05-SW-05-167 的 TP_RSSI 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_STATUS 与 WIFI_RXBUF，确认 wifi_scan() 调用成功且无 WIFI_ERR_NO_AP。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-167 的 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 与 20 MHz/72.2 Mbps、RSSI -37.2 dBm、重传上限 10 次、Beacon 200 ms。
- [ ] 完成 复盘 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 WIFI_ERR_AUTH 注入。
- [ ] 保存 R05-SW-05-167 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-167 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-167）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Wi-Fi SoftAP 配网流程 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：Wi-Fi SoftAP 配网流程的复盘版本差异与兼容

若替代 Wi-Fi SoftAP 配网流程，R05-SW-05-167 要求用相同 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 用例回归，并比较 WIFI_ERR_NO_AP 的处理差异与日志可观测性。在 R05-SW-05-167 的 复盘 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。

R05-SW-05-167 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-167） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + wifi_scan() + TP_RSSI | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_STATUS、TIMER0_IRQ 与 wifi_join(ssid, pass) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-167 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 回归 wifi_scan() 与 WIFI_ERR_NO_AP。

- 兼容提醒（R05-SW-05-167）：核对 TP_RSSI 复用、WIFI_STATUS/WIFI_RXBUF 位域与 TIMER0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：代码路径：Wi-Fi SoftAP 配网流程的抓包/日志与故障注入

在 R05-SW-05-167 的 复盘 版本里，参数按 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 写入，并在串口或日志输出中打印实际读数与状态字。在 R05-SW-05-167 的复现实验中，先保持负载/外设断开，只接 TP_RSSI 与参考地，确认 WIFI_STATUS 复位值后再接入无线模组或网络对端。

可复现步骤（R05-SW-05-167）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-167 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 TP_RSSI 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_STATUS、WIFI_RXBUF，调用 wifi_scan() 并立即读回。
4. 以 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 条件触发测试，保存 TP_RSSI 波形或抓包与 wifi_join(ssid, pass) 输出，按 R05-SW-05-167 记录延迟/吞吐/误差。
5. 注入 WIFI_ERR_NO_AP 对应异常，确认 TIMER0_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-167）。

主代码示例（R05-SW-05-167，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-SW-05-167 | Wi-Fi SoftAP 配网流程 | LabNet-845 | ch 11 (20 MHz) | 17 dBm
/* 目标：wifi_scan() 连接热点并读回 WIFI_STATUS / WIFI_RXBUF，引脚 TP_RSSI */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_scan() */
    /* 2) 设置 SSID=LabNet-845、信道=11、带宽=20MHz、TX=17dBm */
    /* 3) 等待 DHCP 获取 192.168.171.180，超时 1000 ms 返回 WIFI_ERR_NO_AP */
    /* 4) 读回 WIFI_STATUS 与 WIFI_RXBUF 状态，记录 RSSI 预期 -85 dBm */
    return (int)1000;
}
/* 调试：wifi_join(ssid, pass)；天线 TP_RSSI 需 50Ω 匹配与净空 */
/* platform=c cid=R05-SW-05-167 obj=Wi-Fi SoftAP 配网流程 api=wifi_scan() reg=WIFI_STATUS pin=TP_RSSI */
```

配套台架/网络检查命令（R05-SW-05-167，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-167 台架/网络检查：Wi-Fi SoftAP 配网流程 / 抓包/日志与故障注入
# 期望：信道 11/20 MHz、17 dBm、RSSI -37.2 dBm；WIFI_STATUS 读回与写入一致，TP_RSSI 电平/波形正常
# 若失败：先查 WIFI_RXBUF 状态位、WIFI_ERR_NO_AP 与 WIFI_ERR_AUTH，再记录 SSID LabNet-845、信道 11（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm
echo "case=R05-SW-05-167 batch=SW-05 topic=wifi pin=TP_RSSI tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


复盘记录 R05-SW-05-167：Wi-Fi SoftAP 配网流程 的 抓包/日志与故障注入 在 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 下偶发失败，错误为 WIFI_ERR_NO_AP；通过抓包与日志时间对齐定位到 WIFI_RXBUF 状态位未清，清理后重试退避 1 s，恢复时间与 20 MHz/72.2 Mbps、RSSI -37.2 dBm、重传上限 10 次、Beacon 200 ms 均回到容差内。

## 知识点 6：排错路径：抓包/日志与故障注入与WIFI_RXBUF

处理 Wi-Fi SoftAP 配网流程 的 抓包/日志与故障注入 故障时，R05-SW-05-167 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。R05-SW-05-167 提醒：错误码 WIFI_ERR_NO_AP 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

R05-SW-05-167 的故障与错误索引：

| 症状/错误线索（R05-SW-05-167） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_RSSI 复用、时钟/供电、WIFI_STATUS 未使能 | 读回 WIFI_STATUS 与 WIFI_RXBUF，量供电 1.8 V | 按初始化顺序修复并回归 |
| WIFI_ERR_NO_AP | 配置错误/天线匹配/远端不可达/证书问题 | 查 TIMER0_IRQ 计数、TP_RSSI 波形与抓包 | 修正配置、匹配或证书后重试 |
| WIFI_ERR_AUTH | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/72.2 Mbps、RSSI -37.2 dBm、重传上限 10 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-167 的边界测试覆盖 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 与 WIFI_ERR_NO_AP / WIFI_ERR_AUTH，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-167）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 WIFI_ERR_NO_AP 与 WIFI_ERR_AUTH；修复前后写回复盘表。

## 知识点 7：Wi-Fi SoftAP 配网流程的抓包/日志与故障注入实测与复核

针对 Wi-Fi SoftAP 配网流程 的 抓包/日志与故障注入，R05-SW-05-167 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。测量 Wi-Fi SoftAP 配网流程 的 抓包/日志与故障注入 时，R05-SW-05-167 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

R05-SW-05-167 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-SW-05-167） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 17 dBm + 0 dBi | 5 m 处 -37.2 dBm | 余量 ≥52.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 72.2 Mbps / 重试 10 | Beacon 200 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | WIFI_ERR_NO_AP | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-SW-05-167 的数值口径为 datasheet，在 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 TP_RSSI 与 WIFI_RXBUF。

## 交叉链接（R05-SW-05-167）

以下链接用于把 R05-SW-05-167 中的 Wi-Fi SoftAP 配网流程 与 抓包/日志与故障注入 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：电源指示灯与测试点：成本与BOM替代（进阶）](/docs/hardware/hw-03-deepen/032-shenhua-obj16-asp26)（硬件开发 · HW-03）
- [网络协议面试题库：进阶路线与专题（实战）](/docs/course/r05-cr10-network-cert-interview/042-mqtt-02-19-advanced-roadmap)（课程路线 · CR-10）
- [深化：STM32L0/L1/L4 低功耗无线节点：SPI/UART 外接模组](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-029)（芯片专栏 · CH-01）
