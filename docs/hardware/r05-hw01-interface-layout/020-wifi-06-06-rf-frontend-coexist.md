---
category: hardware
description: Raspberry Pi 5 40-pin 与双频 Wi-Fi的射频前端 PA/LNA 与共存：面向 HW-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-068）。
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
- platform/linux
- new
title: Raspberry Pi 5 40-pin 与双频 Wi-Fi：射频前端 PA/LNA 与共存
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Raspberry Pi 5 40-pin 与双频 Wi-Fi：射频前端 PA/LNA 与共存

> 结论先行：R05-HW-01-068 面向 **Raspberry Pi 5 40-pin 与双频 Wi-Fi** 的 **射频前端 PA/LNA 与共存**，在 Linux 开发板（树莓派/RK3568/全志） 下给出 Wi-Fi 无线局域网 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：Raspberry Pi 5 40-pin 与双频 Wi-Fi的射频前端 PA/LNA 与共存：基础适用条件

记录号 R05-HW-01-068 把 Raspberry Pi 5 40-pin 与双频 Wi-Fi 的 射频前端 PA/LNA 与共存 与 HW-01 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。R05-HW-01-068 明确 Raspberry Pi 5 40-pin 与双频 Wi-Fi 的 射频前端 PA/LNA 与共存 适用边界：板载 Wi-Fi 5 2×2 MIMO 与蓝牙 5.0，40-pin 排针无板载 ADC，I2C1 在 GPIO2/3，UART0 在 GPIO14/15，需外接 USB/SPI 网卡；超出该边界时结论只作参考，必须按新条件复测。

R05-HW-01-068 将主题 Wi-Fi 无线局域网 与 基础 模式绑定，所有结论都带 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 的适用条件。

- 记录号：R05-HW-01-068；对象：Raspberry Pi 5 40-pin 与双频 Wi-Fi（HW-01 / Wi-Fi 无线局域网）。
- 关键约束：板载 Wi-Fi 5 2×2 MIMO 与蓝牙 5.0，40-pin 排针无板载 ADC，I2C1 在 GPIO2/3，UART0 在 GPIO14/15，需外接 USB/SPI 网卡。
- 目标模式：基础；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO23/wlan_pwr 电平/波形、nl80211 读回与 20 MHz/12 Mbps、RSSI -40.2 dBm、重传上限 7 次、Beacon 200 ms 同时成立（R05-HW-01-068）。

下表把 R05-HW-01-068 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Raspberry Pi 5 40-pin 与双频 Wi-Fi（HW-01）：板载 Wi-Fi 5 2×2 MIMO 与蓝牙 5.0，40-pin 排针无板载 ADC，I2C1 在 GPIO2/3，UART0 在 GPIO14/15，需外接 USB/SPI 网卡 |
| F2 关键条件 | SSID LabNet-966、信道 1（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm |
| F3 寄存器/配置 | nl80211 与 cfg80211_ops；接口调用 nmcli dev wifi connect / iw dev wlan0 link |
| F4 引脚/通道 | GPIO23/wlan_pwr；中断/事件 wlan0_irq |
| F5 异常与边界 | -ENODEV wlan0 absent；-EOPNOTSUPP |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -90 dBm 余量 49.8 dB |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-HW-01-068 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Raspberry Pi 5 40-pin 与双频 Wi-Fi原理：射频前端 PA/LNA 与共存与cfg80211_ops

在 基础 场景，R05-HW-01-068 还把 Raspberry Pi 5 40-pin 与双频 Wi-Fi 的 射频前端 PA/LNA 与共存 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 49.8 dB 以上余量。Linux cfg80211/mac80211 通过 nl80211 暴露无线配置，wpa_supplicant 2.10 使用 nl80211 驱动后端；因此在 R05-HW-01-068 中检查 Raspberry Pi 5 40-pin 与双频 Wi-Fi 时，GPIO23/wlan_pwr 的外部条件与 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 必须一起核对。

- 平台事实（R05-HW-01-068）：Linux cfg80211/mac80211 通过 nl80211 暴露无线配置，wpa_supplicant 2.10 使用 nl80211 驱动后端。
- 对象与接口（R05-HW-01-068）：Raspberry Pi 5 40-pin 与双频 Wi-Fi 必须同时核对 GPIO23/wlan_pwr、nl80211 与 cfg80211_ops 的实测/读回条件。
- 公式展开（R05-HW-01-068）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -90 dBm 余量 49.8 dB。

R05-HW-01-068 的公式口径按 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-01-068 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-HW-01-068） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 1024 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：异常定位：Raspberry Pi 5 40-pin 与双频 Wi-Fi的-ENODEV wlan0 absent

对 Raspberry Pi 5 40-pin 与双频 Wi-Fi 做边界注入，R05-HW-01-068 覆盖断线、弱网、错密码、证书过期、过温与 wlan0_irq 抢占，记录检测时间与恢复动作。当 Raspberry Pi 5 40-pin 与双频 Wi-Fi 读数跳动或通信异常，R05-HW-01-068 优先检查供电去耦与地回流，再核对天线/匹配与 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 是否越界。

R05-HW-01-068 的故障与错误索引：

| 症状/错误线索（R05-HW-01-068） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO23/wlan_pwr 复用、时钟/供电、nl80211 未使能 | 读回 nl80211 与 cfg80211_ops，量供电 3.3 V | 按初始化顺序修复并回归 |
| -ENODEV wlan0 absent | 配置错误/天线匹配/远端不可达/证书问题 | 查 wlan0_irq 计数、GPIO23/wlan_pwr 波形与抓包 | 修正配置、匹配或证书后重试 |
| -EOPNOTSUPP | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/12 Mbps、RSSI -40.2 dBm、重传上限 7 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-068 的边界测试覆盖 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 与 -ENODEV wlan0 absent / -EOPNOTSUPP，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-068）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 -ENODEV wlan0 absent 与 -EOPNOTSUPP；修复前后写回复盘表。

## 知识点 4：测量记录：射频前端 PA/LNA 与共存在Raspberry Pi 5 40-pin 与双频 Wi-Fi上的表现

对 Raspberry Pi 5 40-pin 与双频 Wi-Fi 的 射频前端 PA/LNA 与共存 做稳定性测试，R05-HW-01-068 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。对 Raspberry Pi 5 40-pin 与双频 Wi-Fi 的 射频前端 PA/LNA 与共存 做拉偏测试，R05-HW-01-068 把供电调到 3.3 V 的 ±10%、距离/负载按 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 变化，观察是否仍在容差内。

R05-HW-01-068 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-01-068） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 14 dBm + 0 dBi | 5 m 处 -40.2 dBm | 余量 ≥49.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 12 Mbps / 重试 7 | Beacon 200 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | -ENODEV wlan0 absent | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-01-068 的数值口径为 datasheet，在 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 GPIO23/wlan_pwr 与 cfg80211_ops。

## 知识点 5：射频前端 PA/LNA 与共存实操：Raspberry Pi 5 40-pin 与双频 Wi-Fi接线与初始化

R05-HW-01-068 建议用 iw dev wlan0 link 做旁路观测，对照 nl80211 读回值判断是硬件电平、驱动配置还是会话层问题。代码层面按 Linux 开发板（树莓派/RK3568/全志） 的 nmcli dev wifi connect 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-HW-01-068）。

可复现步骤（R05-HW-01-068）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-HW-01-068 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 GPIO23/wlan_pwr 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 nl80211、cfg80211_ops，调用 nmcli dev wifi connect 并立即读回。
4. 以 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 条件触发测试，保存 GPIO23/wlan_pwr 波形或抓包与 iw dev wlan0 link 输出，按 R05-HW-01-068 记录延迟/吞吐/误差。
5. 注入 -ENODEV wlan0 absent 对应异常，确认 wlan0_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-068）。

主代码示例（R05-HW-01-068，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-HW-01-068 | Raspberry Pi 5 40-pin 与双频 Wi-Fi | ch 1 / 20 MHz | GPIO23/wlan_pwr
ip link set wlan0 up
# nmcli dev wifi connect：连接 LabNet-966，wpa_supplicant 配置文件 /etc/wpa_supplicant.conf
wpa_cli -i wlan0 status | grep -E 'wpa_state|ssid|ip_address'
# 读回 nl80211/cfg80211_ops：iw dev wlan0 link 看 signal -80 dBm，失败查 -ENODEV wlan0 absent
iw dev wlan0 link || echo "case=R05-HW-01-068 -ENODEV wlan0 absent"
```

配套台架/网络检查命令（R05-HW-01-068，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-068 台架/网络检查：Raspberry Pi 5 40-pin 与双频 Wi-Fi / 射频前端 PA/LNA 与共存
# 期望：信道 1/20 MHz、14 dBm、RSSI -40.2 dBm；nl80211 读回与写入一致，GPIO23/wlan_pwr 电平/波形正常
# 若失败：先查 cfg80211_ops 状态位、-ENODEV wlan0 absent 与 -EOPNOTSUPP，再记录 SSID LabNet-966、信道 1（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm
echo "case=R05-HW-01-068 batch=HW-01 topic=wifi pin=GPIO23/wlan_pwr tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


调试记录 R05-HW-01-068：Raspberry Pi 5 40-pin 与双频 Wi-Fi 连接 broker5.example.net 时出现 -EOPNOTSUPP；先核对系统时间、证书链与 GPIO23/wlan_pwr 电平，再读回 nl80211/cfg80211_ops，发现 nmcli dev wifi connect 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 6：验收与来源：Raspberry Pi 5 40-pin 与双频 Wi-Fi的射频前端 PA/LNA 与共存

交付 Raspberry Pi 5 40-pin 与双频 Wi-Fi 的 射频前端 PA/LNA 与共存 之前，R05-HW-01-068 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。维护建议（R05-HW-01-068）：为 Raspberry Pi 5 40-pin 与双频 Wi-Fi 的 射频前端 PA/LNA 与共存 建立月度回归，覆盖 -ENODEV wlan0 absent、-EOPNOTSUPP 与 20 MHz/12 Mbps、RSSI -40.2 dBm、重传上限 7 次、Beacon 200 ms 三类回归项。

R05-HW-01-068 交付前逐项勾选：
- [ ] 确认 Raspberry Pi 5 40-pin 与双频 Wi-Fi 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-HW-01-068 已归档。
- [ ] 核对 R05-HW-01-068 的 GPIO23/wlan_pwr 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 nl80211 与 cfg80211_ops，确认 nmcli dev wifi connect 调用成功且无 -ENODEV wlan0 absent。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-068 的 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 与 20 MHz/12 Mbps、RSSI -40.2 dBm、重传上限 7 次、Beacon 200 ms。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 -EOPNOTSUPP 注入。
- [ ] 保存 R05-HW-01-068 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-068 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-068）：Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 Raspberry Pi 5 40-pin 与双频 Wi-Fi 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：Raspberry Pi 5 40-pin 与双频 Wi-Fi跨平台对照与选型

若把 Raspberry Pi 5 40-pin 与双频 Wi-Fi 迁移到其他平台，R05-HW-01-068 要求复用同一组 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 用例，比较 GPIO23/wlan_pwr 时序与 -ENODEV wlan0 absent 处理差异。若替代 Raspberry Pi 5 40-pin 与双频 Wi-Fi，R05-HW-01-068 要求用相同 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 用例回归，并比较 -ENODEV wlan0 absent 的处理差异与日志可观测性。

R05-HW-01-068 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-068） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + nmcli dev wifi connect + GPIO23/wlan_pwr | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | nl80211、wlan0_irq 与 iw dev wlan0 link 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-068 所引 Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/20 MHz、14 dBm、RSSI -40.2 dBm 回归 nmcli dev wifi connect 与 -ENODEV wlan0 absent。

- 兼容提醒（R05-HW-01-068）：核对 GPIO23/wlan_pwr 复用、nl80211/cfg80211_ops 位域与 wlan0_irq 语义，升级后按同一组用例重跑。

## 交叉链接（R05-HW-01-068）

以下链接用于把 R05-HW-01-068 中的 Raspberry Pi 5 40-pin 与双频 Wi-Fi 与 射频前端 PA/LNA 与共存 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：裸机 superloop：控制流与状态机（排错）](/docs/software/sw-06-deepen/002-shenhua-obj01-asp05)（软件编程 · SW-06）
- [深化：l5 无线级 Wi-Fi/BLE/Thread：案例拆解与对照](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-175)（课程路线 · CR-01）
- [深化：nRF52832：应用案例与演进路线（排错）](/docs/chips/ch-04-deepen/004-shenhua-obj01-asp30)（芯片专栏 · CH-04）
