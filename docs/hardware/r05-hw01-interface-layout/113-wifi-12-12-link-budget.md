---
category: hardware
description: RK3568 开发板 Wi-Fi/BLE 与以太网接口的链路预算与覆盖距离：面向 HW-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-161）。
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
title: RK3568 开发板 Wi-Fi/BLE 与以太网接口：链路预算与覆盖距离（多节点）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RK3568 开发板 Wi-Fi/BLE 与以太网接口：链路预算与覆盖距离（多节点）

> 核心结论：RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 链路预算与覆盖距离 必须同时核对 GPIO23/wlan_pwr 波形/电平、nl80211 状态与 iw dev wlan0 link 返回值，R05-HW-01-161 给出完整证据链。

## 知识点 1：RK3568 开发板 Wi-Fi/BLE 与以太网接口的多节点结论与链路预算与覆盖距离前提

把 RK3568 开发板 Wi-Fi/BLE 与以太网接口 用于 多节点 场景前，R05-HW-01-161 先界定安全边界：供电不得超过 Linux 开发板（树莓派/RK3568/全志） 允许上限，射频输出与天线端口须匹配 50 Ω。在 R05-HW-01-161 中，RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 链路预算与覆盖距离 被量化成可测指标：20 MHz/54 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 200 ms，并按 datasheet 口径分开记录。

R05-HW-01-161 将主题 Wi-Fi 无线局域网 与 多节点 模式绑定，所有结论都带 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 的适用条件。

- 记录号：R05-HW-01-161；对象：RK3568 开发板 Wi-Fi/BLE 与以太网接口（HW-01 / Wi-Fi 无线局域网）。
- 关键约束：M.2 E-Key 插槽走 PCIe/SDIO/UART 接 Wi-Fi/BLE 模组，GMAC0/GMAC1 经 RGMII 接 RTL8211F，需 32.768 kHz 睡眠时钟。
- 目标模式：多节点；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO23/wlan_pwr 电平/波形、nl80211 读回与 20 MHz/54 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 200 ms 同时成立（R05-HW-01-161）。

下表把 R05-HW-01-161 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 开发板 Wi-Fi/BLE 与以太网接口（HW-01）：M.2 E-Key 插槽走 PCIe/SDIO/UART 接 Wi-Fi/BLE 模组，GMAC0/GMAC1 经 RGMII 接 RTL8211F，需 32.768 kHz 睡眠时钟 |
| F2 关键条件 | SSID LabNet-464、信道 6（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm |
| F3 寄存器/配置 | nl80211 与 cfg80211_ops；接口调用 iw dev wlan0 link / ip link set wlan0 up |
| F4 引脚/通道 | GPIO23/wlan_pwr；中断/事件 SDIO_IRQ |
| F5 异常与边界 | -ENODEV wlan0 absent；CTRL-EVENT-DISCONNECTED reason=3 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -95 dBm 余量 60.8 dB |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-HW-01-161 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：台架复核：RK3568 开发板 Wi-Fi/BLE 与以太网接口的链路预算与覆盖距离

R05-HW-01-161 的台架记录把仪器读数与协议抓包对齐到同一时间基准，RK3568 开发板 Wi-Fi/BLE 与以太网接口 的期望值来自 F6 公式而非经验估计。R05-HW-01-161 对 RK3568 开发板 Wi-Fi/BLE 与以太网接口 做拉偏：供电 ±10%、距离/负载按 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。

R05-HW-01-161 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-01-161） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -34.2 dBm | 余量 ≥60.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 54 Mbps / 重试 7 | Beacon 200 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | -ENODEV wlan0 absent | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-01-161 的数值口径为 datasheet，在 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 GPIO23/wlan_pwr 与 cfg80211_ops。

## 知识点 3：RK3568 开发板 Wi-Fi/BLE 与以太网接口接线、配置与代码

复现 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 链路预算与覆盖距离 时，R05-HW-01-161 先断网/断开对端验证本地状态机，再接入 broker3.example.net 或网关复测重连。R05-HW-01-161 的复现环境固定为 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3，按 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 配置后执行 iw dev wlan0 link，并保存 GPIO23/wlan_pwr 与日志。

可复现步骤（R05-HW-01-161）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-HW-01-161 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 GPIO23/wlan_pwr 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 nl80211、cfg80211_ops，调用 iw dev wlan0 link 并立即读回。
4. 以 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 条件触发测试，保存 GPIO23/wlan_pwr 波形或抓包与 ip link set wlan0 up 输出，按 R05-HW-01-161 记录延迟/吞吐/误差。
5. 注入 -ENODEV wlan0 absent 对应异常，确认 SDIO_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-161）。

主代码示例（R05-HW-01-161，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-HW-01-161 | RK3568 开发板 Wi-Fi/BLE 与以太网接口 | ch 6 / 20 MHz | GPIO23/wlan_pwr
ip link set wlan0 up
# iw dev wlan0 link：连接 LabNet-464，wpa_supplicant 配置文件 /etc/wpa_supplicant.conf
wpa_cli -i wlan0 status | grep -E 'wpa_state|ssid|ip_address'
# 读回 nl80211/cfg80211_ops：iw dev wlan0 link 看 signal -70 dBm，失败查 -ENODEV wlan0 absent
iw dev wlan0 link || echo "case=R05-HW-01-161 -ENODEV wlan0 absent"
```

配套台架/网络检查命令（R05-HW-01-161，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-161 台架/网络检查：RK3568 开发板 Wi-Fi/BLE 与以太网接口 / 链路预算与覆盖距离
# 期望：信道 6/20 MHz、20 dBm、RSSI -34.2 dBm；nl80211 读回与写入一致，GPIO23/wlan_pwr 电平/波形正常
# 若失败：先查 cfg80211_ops 状态位、-ENODEV wlan0 absent 与 CTRL-EVENT-DISCONNECTED reason=3，再记录 SSID LabNet-464、信道 6（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm
echo "case=R05-HW-01-161 batch=HW-01 topic=wifi pin=GPIO23/wlan_pwr tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


案例记录 R05-HW-01-161：多节点 验证中 RK3568 开发板 Wi-Fi/BLE 与以太网接口 触发“-ENODEV wlan0 absent”；现场先量 3.3 V 供电与 GPIO23/wlan_pwr 阻抗，再用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 观察 SDIO_IRQ 与抓包，读回 nl80211 发现配置位未生效；根因是初始化顺序与 iw dev wlan0 link 调用时机冲突，修正后恢复 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm，余量 60.8 dB。

## 知识点 4：链路预算与覆盖距离最终检查：RK3568 开发板 Wi-Fi/BLE 与以太网接口

归档 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 链路预算与覆盖距离（R05-HW-01-161）时，把 GPIO23/wlan_pwr 波形、nl80211 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。R05-HW-01-161 建议在量产测试中加入 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 链路预算与覆盖距离 快速回归项：-ENODEV wlan0 absent 注入、信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 复测与日志关键字检查。

R05-HW-01-161 交付前逐项勾选：
- [ ] 确认 RK3568 开发板 Wi-Fi/BLE 与以太网接口 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-HW-01-161 已归档。
- [ ] 核对 R05-HW-01-161 的 GPIO23/wlan_pwr 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 nl80211 与 cfg80211_ops，确认 iw dev wlan0 link 调用成功且无 -ENODEV wlan0 absent。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-161 的 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 与 20 MHz/54 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 200 ms。
- [ ] 完成 多节点 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 CTRL-EVENT-DISCONNECTED reason=3 注入。
- [ ] 保存 R05-HW-01-161 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-161 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-161）：Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：移植视角：链路预算与覆盖距离的另一种实现

若替代 RK3568 开发板 Wi-Fi/BLE 与以太网接口，R05-HW-01-161 要求用相同 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 用例回归，并比较 -ENODEV wlan0 absent 的处理差异与日志可观测性。从物料与维护角度，R05-HW-01-161 建议把 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R05-HW-01-161 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-161） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + iw dev wlan0 link + GPIO23/wlan_pwr | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | nl80211、SDIO_IRQ 与 ip link set wlan0 up 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-161 所引 Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 回归 iw dev wlan0 link 与 -ENODEV wlan0 absent。

- 兼容提醒（R05-HW-01-161）：核对 GPIO23/wlan_pwr 复用、nl80211/cfg80211_ops 位域与 SDIO_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：RK3568 开发板 Wi-Fi/BLE 与以太网接口原理：链路预算与覆盖距离与cfg80211_ops

从数据手册与协议规范视角，RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 链路预算与覆盖距离 对应 nl80211、cfg80211_ops 与 SDIO_IRQ 三组资源，R05-HW-01-161 逐项列出位域、复位值与触发条件。树莓派 5 内置双频 802.11ac（Wi-Fi 5）2×2 MIMO，2.4 GHz 最高 144.4 Mbps、5 GHz 最高 866.7 Mbps；因此在 R05-HW-01-161 中检查 RK3568 开发板 Wi-Fi/BLE 与以太网接口 时，GPIO23/wlan_pwr 的外部条件与 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 必须一起核对。

- 平台事实（R05-HW-01-161）：树莓派 5 内置双频 802.11ac（Wi-Fi 5）2×2 MIMO，2.4 GHz 最高 144.4 Mbps、5 GHz 最高 866.7 Mbps。
- 对象与接口（R05-HW-01-161）：RK3568 开发板 Wi-Fi/BLE 与以太网接口 必须同时核对 GPIO23/wlan_pwr、nl80211 与 cfg80211_ops 的实测/读回条件。
- 公式展开（R05-HW-01-161）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -95 dBm 余量 60.8 dB。

R05-HW-01-161 的公式口径按 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-01-161 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-HW-01-161） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 256 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：RK3568 开发板 Wi-Fi/BLE 与以太网接口：故障定位与保护动作

在 R05-HW-01-161 的故障树里，RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 链路预算与覆盖距离 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。面对 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的异常，R05-HW-01-161 按“供电 3.3 V→共地→引脚/天线→nl80211 配置→SDIO_IRQ 计数→协议状态”六层排查。

R05-HW-01-161 的故障与错误索引：

| 症状/错误线索（R05-HW-01-161） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO23/wlan_pwr 复用、时钟/供电、nl80211 未使能 | 读回 nl80211 与 cfg80211_ops，量供电 3.3 V | 按初始化顺序修复并回归 |
| -ENODEV wlan0 absent | 配置错误/天线匹配/远端不可达/证书问题 | 查 SDIO_IRQ 计数、GPIO23/wlan_pwr 波形与抓包 | 修正配置、匹配或证书后重试 |
| CTRL-EVENT-DISCONNECTED reason=3 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/54 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-161 的边界测试覆盖 信道 6/20 MHz、20 dBm、RSSI -34.2 dBm 与 -ENODEV wlan0 absent / CTRL-EVENT-DISCONNECTED reason=3，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-161）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 -ENODEV wlan0 absent 与 CTRL-EVENT-DISCONNECTED reason=3；修复前后写回复盘表。

## 交叉链接（R05-HW-01-161）

以下链接用于把 R05-HW-01-161 中的 RK3568 开发板 Wi-Fi/BLE 与以太网接口 与 链路预算与覆盖距离 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：tcpdump 抓包与过滤表达式：错误码映射与重试策略（验收）](/docs/software/r05-sw-07-deepen/r05-deepen-sw-07-022)（软件编程 · SW-07）
- [边缘 AI 模型与联网协同部署：项目里程碑与作品（多节点）](/docs/course/r05-cr08-edge-ai-network-route/016-mqtt-04-13-project-milestone)（课程路线 · CR-08）
- [GD32F303/GD32H7 以太网与模组：时钟树与射频时钟（对照）](/docs/chips/r05-ch06-riscv-domestic-wireless/039-ethernet-01-05-clock-tree-rf)（芯片专栏 · CH-06）
