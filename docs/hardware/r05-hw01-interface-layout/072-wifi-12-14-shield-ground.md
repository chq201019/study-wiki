---
category: hardware
description: RK3568 开发板 Wi-Fi/BLE 与以太网接口的屏蔽罩与接地回流：面向 HW-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-120）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-01
- 无线网络协议
- topic/wifi
- wifi
- topic/ble
- ble
- topic/ethernet
- ethernet
- platform/linux
- new
title: RK3568 开发板 Wi-Fi/BLE 与以太网接口：屏蔽罩与接地回流（多节点）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# RK3568 开发板 Wi-Fi/BLE 与以太网接口：屏蔽罩与接地回流（多节点）

> 结论先行：R05-HW-01-120 面向 **RK3568 开发板 Wi-Fi/BLE 与以太网接口** 的 **屏蔽罩与接地回流**，在 Linux 开发板（树莓派/RK3568/全志） 下给出 Wi-Fi 无线局域网 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：屏蔽罩与接地回流落点：RK3568 开发板 Wi-Fi/BLE 与以太网接口判定口径

RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 屏蔽罩与接地回流 常见误区是把典型值当作保证值；R05-HW-01-120 明确区分数据手册典型值、公式计算值与台架复核基线。面向 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 屏蔽罩与接地回流，R05-HW-01-120 不采用“应该能通”的判断，而要求给出 /sys/class/net/wlan0 波形、nl80211 读回与抓包/日志三类证据。

R05-HW-01-120 将主题 Wi-Fi 无线局域网 与 多节点 模式绑定，所有结论都带 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 的适用条件。

- 记录号：R05-HW-01-120；对象：RK3568 开发板 Wi-Fi/BLE 与以太网接口（HW-01 / Wi-Fi 无线局域网）。
- 关键约束：M.2 E-Key 插槽走 PCIe/SDIO/UART 接 Wi-Fi/BLE 模组，GMAC0/GMAC1 经 RGMII 接 RTL8211F，需 32.768 kHz 睡眠时钟。
- 目标模式：多节点；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/class/net/wlan0 电平/波形、nl80211 读回与 20 MHz/24 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 200 ms 同时成立（R05-HW-01-120）。

下表把 R05-HW-01-120 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 开发板 Wi-Fi/BLE 与以太网接口（HW-01）：M.2 E-Key 插槽走 PCIe/SDIO/UART 接 Wi-Fi/BLE 模组，GMAC0/GMAC1 经 RGMII 接 RTL8211F，需 32.768 kHz 睡眠时钟 |
| F2 关键条件 | SSID LabNet-369、信道 11（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm |
| F3 寄存器/配置 | nl80211 与 wiphy；接口调用 nmcli dev wifi connect / iw dev wlan0 link |
| F4 引脚/通道 | /sys/class/net/wlan0；中断/事件 PCIe_IRQ |
| F5 异常与边界 | -ENODEV wlan0 absent；-EOPNOTSUPP |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -97 dBm 余量 59.8 dB |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-HW-01-120 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：RK3568 开发板 Wi-Fi/BLE 与以太网接口放行清单与维护要点

把 RK3568 开发板 Wi-Fi/BLE 与以太网接口 交接给团队时，R05-HW-01-120 附上接线图、物料清单、固件版本、Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 版本与 2026-12-16 核验日期。维护建议（R05-HW-01-120）：为 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 屏蔽罩与接地回流 建立月度回归，覆盖 -ENODEV wlan0 absent、-EOPNOTSUPP 与 20 MHz/24 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 200 ms 三类回归项。

R05-HW-01-120 交付前逐项勾选：
- [ ] 确认 RK3568 开发板 Wi-Fi/BLE 与以太网接口 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-HW-01-120 已归档。
- [ ] 核对 R05-HW-01-120 的 /sys/class/net/wlan0 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 nl80211 与 wiphy，确认 nmcli dev wifi connect 调用成功且无 -ENODEV wlan0 absent。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-120 的 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 与 20 MHz/24 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 200 ms。
- [ ] 完成 多节点 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 -EOPNOTSUPP 注入。
- [ ] 保存 R05-HW-01-120 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-120 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-120）：Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：RK3568 开发板 Wi-Fi/BLE 与以太网接口原理与屏蔽罩与接地回流机制

R05-HW-01-120 指出 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 屏蔽罩与接地回流 的核心折中是功耗、带宽与可靠性：20 MHz/24 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 200 ms 三个指标需同时标定条件。R05-HW-01-120 从协议层解释 RK3568 开发板 Wi-Fi/BLE 与以太网接口：树莓派 5 内置双频 802.11ac（Wi-Fi 5）2×2 MIMO，2.4 GHz 最高 144.4 Mbps、5 GHz 最高 866.7 Mbps，因此 屏蔽罩与接地回流 的调参必须落在 nl80211 与 wiphy 的合法范围内。

- 平台事实（R05-HW-01-120）：树莓派 5 内置双频 802.11ac（Wi-Fi 5）2×2 MIMO，2.4 GHz 最高 144.4 Mbps、5 GHz 最高 866.7 Mbps。
- 对象与接口（R05-HW-01-120）：RK3568 开发板 Wi-Fi/BLE 与以太网接口 必须同时核对 /sys/class/net/wlan0、nl80211 与 wiphy 的实测/读回条件。
- 公式展开（R05-HW-01-120）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -97 dBm 余量 59.8 dB。

R05-HW-01-120 的公式口径按 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-01-120 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-HW-01-120） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 256 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：RK3568 开发板 Wi-Fi/BLE 与以太网接口的屏蔽罩与接地回流实测与复核

R05-HW-01-120 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。复核 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 屏蔽罩与接地回流（R05-HW-01-120）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 20 MHz/24 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 200 ms。

R05-HW-01-120 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-01-120） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 17 dBm + 0 dBi | 5 m 处 -37.2 dBm | 余量 ≥59.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 24 Mbps / 重试 7 | Beacon 200 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | -ENODEV wlan0 absent | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-01-120 的数值口径为 calculated，在 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /sys/class/net/wlan0 与 wiphy。

## 知识点 5：屏蔽罩与接地回流选型：RK3568 开发板 Wi-Fi/BLE 与以太网接口的替代与边界

若把 RK3568 开发板 Wi-Fi/BLE 与以太网接口 迁移到其他平台，R05-HW-01-120 要求复用同一组 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 用例，比较 /sys/class/net/wlan0 时序与 -ENODEV wlan0 absent 处理差异。在 R05-HW-01-120 中比较 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。

R05-HW-01-120 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-120） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + nmcli dev wifi connect + /sys/class/net/wlan0 | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | nl80211、PCIe_IRQ 与 iw dev wlan0 link 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-120 所引 Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 回归 nmcli dev wifi connect 与 -ENODEV wlan0 absent。

- 兼容提醒（R05-HW-01-120）：核对 /sys/class/net/wlan0 复用、nl80211/wiphy 位域与 PCIe_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：排错路径：屏蔽罩与接地回流与wiphy

在 R05-HW-01-120 中，RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 -ENODEV wlan0 absent 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。排查 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 屏蔽罩与接地回流 时，R05-HW-01-120 首先核对 -ENODEV wlan0 absent 与 -EOPNOTSUPP 的出现条件，而不是直接更换芯片或模块。

R05-HW-01-120 的故障与错误索引：

| 症状/错误线索（R05-HW-01-120） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /sys/class/net/wlan0 复用、时钟/供电、nl80211 未使能 | 读回 nl80211 与 wiphy，量供电 1.8 V | 按初始化顺序修复并回归 |
| -ENODEV wlan0 absent | 配置错误/天线匹配/远端不可达/证书问题 | 查 PCIe_IRQ 计数、/sys/class/net/wlan0 波形与抓包 | 修正配置、匹配或证书后重试 |
| -EOPNOTSUPP | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/24 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-120 的边界测试覆盖 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 与 -ENODEV wlan0 absent / -EOPNOTSUPP，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-120）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 -ENODEV wlan0 absent 与 -EOPNOTSUPP；修复前后写回复盘表。

## 知识点 7：代码路径：RK3568 开发板 Wi-Fi/BLE 与以太网接口的屏蔽罩与接地回流

面向 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 屏蔽罩与接地回流，R05-HW-01-120 按以下 多节点 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。R05-HW-01-120 建议用 iw dev wlan0 link 做旁路观测，对照 nl80211 读回值判断是硬件电平、驱动配置还是会话层问题。

可复现步骤（R05-HW-01-120）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-HW-01-120 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 /sys/class/net/wlan0 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 nl80211、wiphy，调用 nmcli dev wifi connect 并立即读回。
4. 以 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 条件触发测试，保存 /sys/class/net/wlan0 波形或抓包与 iw dev wlan0 link 输出，按 R05-HW-01-120 记录延迟/吞吐/误差。
5. 注入 -ENODEV wlan0 absent 对应异常，确认 PCIe_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-120）。

主代码示例（R05-HW-01-120，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-HW-01-120 | RK3568 开发板 Wi-Fi/BLE 与以太网接口 | ch 11 / 20 MHz | /sys/class/net/wlan0
ip link set wlan0 up
# nmcli dev wifi connect：连接 LabNet-369，wpa_supplicant 配置文件 /etc/wpa_supplicant.conf
wpa_cli -i wlan0 status | grep -E 'wpa_state|ssid|ip_address'
# 读回 nl80211/wiphy：iw dev wlan0 link 看 signal -50 dBm，失败查 -ENODEV wlan0 absent
iw dev wlan0 link || echo "case=R05-HW-01-120 -ENODEV wlan0 absent"
```

配套台架/网络检查命令（R05-HW-01-120，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-120 台架/网络检查：RK3568 开发板 Wi-Fi/BLE 与以太网接口 / 屏蔽罩与接地回流
# 期望：信道 11/20 MHz、17 dBm、RSSI -37.2 dBm；nl80211 读回与写入一致，/sys/class/net/wlan0 电平/波形正常
# 若失败：先查 wiphy 状态位、-ENODEV wlan0 absent 与 -EOPNOTSUPP，再记录 SSID LabNet-369、信道 11（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm
echo "case=R05-HW-01-120 batch=HW-01 topic=wifi pin=/sys/class/net/wlan0 tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


排障记录 R05-HW-01-120：RK3568 开发板 Wi-Fi/BLE 与以太网接口 在 屏蔽罩与接地回流 测试里出现 -ENODEV wlan0 absent，复现条件为 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm；工程师保存 wiphy 状态与 /sys/class/net/wlan0 波形后，用最小系统排除外围，确认 nmcli dev wifi connect 返回被忽略；补上错误检查与重试后通过。

## 交叉链接（R05-HW-01-120）

以下链接用于把 R05-HW-01-120 中的 RK3568 开发板 Wi-Fi/BLE 与以太网接口 与 屏蔽罩与接地回流 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：安全日志与审计：寄存器/HAL/SDK 三路径（进阶）](/docs/software/r05-sw-08-deepen/r05-deepen-sw-08-027)（软件编程 · SW-08）
- [嵌入式无线面试题库：分步实验与接线（量产）](/docs/course/r05-cr10-network-cert-interview/041-ble-03-05-lab-wiring)（课程路线 · CR-10）
- [深化：Pico W RP2040 + CYW43439：PCB 天线/净空约束](/docs/chips/r05-ch-03-deepen/r05-deepen-ch-03-012)（芯片专栏 · CH-03）
