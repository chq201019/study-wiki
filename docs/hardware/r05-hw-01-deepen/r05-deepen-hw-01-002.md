---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/041-shenhua-obj04-asp01.md
deepened_in: 第2层R05
description: RK3568 开发板 Wi-Fi/BLE 与以太网接口的量产校准与测试点：面向 HW-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-002）。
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
- extra_deepen
title: 深化：RK3568 开发板 Wi-Fi/BLE 与以太网接口：量产校准与测试点（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：RK3568 开发板 Wi-Fi/BLE 与以太网接口：量产校准与测试点（低功耗）

> 本页速览：围绕 **RK3568 开发板 Wi-Fi/BLE 与以太网接口** 的 **量产校准与测试点**，以记录号 R05-HW-01-002 固定 HW-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：RK3568 开发板 Wi-Fi/BLE 与以太网接口的量产校准与测试点：低功耗适用条件

若只能保留一项验收证据，R05-HW-01-002 选择 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。R05-HW-01-002 把 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 量产校准与测试点 当作端到端链路问题处理：从 GPIO23/wlan_pwr 物理层到 nmcli dev wifi connect 应用层逐段留证，任何单点假设都要被测量推翻。

R05-HW-01-002 将主题 Wi-Fi 无线局域网 与 低功耗 模式绑定，所有结论都带 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-HW-01-002；对象：RK3568 开发板 Wi-Fi/BLE 与以太网接口（HW-01 / Wi-Fi 无线局域网）。
- 关键约束：M.2 E-Key 插槽走 PCIe/SDIO/UART 接 Wi-Fi/BLE 模组，GMAC0/GMAC1 经 RGMII 接 RTL8211F，需 32.768 kHz 睡眠时钟。
- 目标模式：低功耗；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO23/wlan_pwr 电平/波形、cfg80211_ops 读回与 20 MHz/72.2 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 100 ms 同时成立（R05-HW-01-002）。

下表把 R05-HW-01-002 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 开发板 Wi-Fi/BLE 与以太网接口（HW-01）：M.2 E-Key 插槽走 PCIe/SDIO/UART 接 Wi-Fi/BLE 模组，GMAC0/GMAC1 经 RGMII 接 RTL8211F，需 32.768 kHz 睡眠时钟 |
| F2 关键条件 | SSID LabNet-518、信道 1（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | cfg80211_ops 与 WPA_SUPPLICANT_CONF；接口调用 wpa_cli status / nmcli dev wifi connect |
| F4 引脚/通道 | GPIO23/wlan_pwr；中断/事件 wlan0_irq |
| F5 异常与边界 | -ENODEV wlan0 absent；-EOPNOTSUPP |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -85 dBm 余量 40.8 dB |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-HW-01-002 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：RK3568 开发板 Wi-Fi/BLE 与以太网接口原理：量产校准与测试点与WPA_SUPPLICANT_CONF

R05-HW-01-002 指出 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 量产校准与测试点 的核心折中是功耗、带宽与可靠性：20 MHz/72.2 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 100 ms 三个指标需同时标定条件。协议状态机视角（R05-HW-01-002）：RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 量产校准与测试点 必须处理连接、认证、数据传输与断开四类事件，-ENODEV wlan0 absent 只是其中一种可观测表象。

- 平台事实（R05-HW-01-002）：树莓派 5 内置双频 802.11ac（Wi-Fi 5）2×2 MIMO，2.4 GHz 最高 144.4 Mbps、5 GHz 最高 866.7 Mbps。
- 对象与接口（R05-HW-01-002）：RK3568 开发板 Wi-Fi/BLE 与以太网接口 必须同时核对 GPIO23/wlan_pwr、cfg80211_ops 与 WPA_SUPPLICANT_CONF 的实测/读回条件。
- 公式展开（R05-HW-01-002）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -85 dBm 余量 40.8 dB。

R05-HW-01-002 的公式口径按 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-01-002 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-HW-01-002） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 5744 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：RK3568 开发板 Wi-Fi/BLE 与以太网接口跨平台对照与选型

在 R05-HW-01-002 的对照表中，RK3568 开发板 Wi-Fi/BLE 与以太网接口 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。在 R05-HW-01-002 中比较 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。

R05-HW-01-002 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + wpa_cli status + GPIO23/wlan_pwr | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | cfg80211_ops、wlan0_irq 与 nmcli dev wifi connect 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-002 所引 Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 回归 wpa_cli status 与 -ENODEV wlan0 absent。

- 兼容提醒（R05-HW-01-002）：核对 GPIO23/wlan_pwr 复用、cfg80211_ops/WPA_SUPPLICANT_CONF 位域与 wlan0_irq 语义，升级后按同一组用例重跑。

## 知识点 4：RK3568 开发板 Wi-Fi/BLE 与以太网接口的量产校准与测试点边界与恢复

如果 RK3568 开发板 Wi-Fi/BLE 与以太网接口 在低功耗唤醒后失效，R05-HW-01-002 检查 cfg80211_ops 是否掉电复位、晶振是否稳定以及 GPIO23/wlan_pwr 是否保持正确电平。R05-HW-01-002 提醒：错误码 -ENODEV wlan0 absent 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

R05-HW-01-002 的故障与错误索引：

| 症状/错误线索（R05-HW-01-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO23/wlan_pwr 复用、时钟/供电、cfg80211_ops 未使能 | 读回 cfg80211_ops 与 WPA_SUPPLICANT_CONF，量供电 3.3 V | 按初始化顺序修复并回归 |
| -ENODEV wlan0 absent | 配置错误/天线匹配/远端不可达/证书问题 | 查 wlan0_irq 计数、GPIO23/wlan_pwr 波形与抓包 | 修正配置、匹配或证书后重试 |
| -EOPNOTSUPP | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/72.2 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-002 的边界测试覆盖 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 与 -ENODEV wlan0 absent / -EOPNOTSUPP，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-002）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 -ENODEV wlan0 absent 与 -EOPNOTSUPP；修复前后写回复盘表。

## 知识点 5：RK3568 开发板 Wi-Fi/BLE 与以太网接口的低功耗台架与判据

测量 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 量产校准与测试点 时，R05-HW-01-002 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。在 R05-HW-01-002 的复核表中，RK3568 开发板 Wi-Fi/BLE 与以太网接口 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。

R05-HW-01-002 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-01-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥40.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 72.2 Mbps / 重试 5 | Beacon 100 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | -ENODEV wlan0 absent | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-01-002 的数值口径为 calculated，在 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 GPIO23/wlan_pwr 与 WPA_SUPPLICANT_CONF。

## 知识点 6：RK3568 开发板 Wi-Fi/BLE 与以太网接口接线、配置与代码

接线前在 R05-HW-01-002 中用万用表确认 3.3 V 电源极性、共地与 GPIO23/wlan_pwr 无短路，再上电执行 wpa_cli status 初始化。R05-HW-01-002 提供的命令只用于教学台架，运行前核对 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。

可复现步骤（R05-HW-01-002）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-HW-01-002 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 GPIO23/wlan_pwr 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 cfg80211_ops、WPA_SUPPLICANT_CONF，调用 wpa_cli status 并立即读回。
4. 以 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 GPIO23/wlan_pwr 波形或抓包与 nmcli dev wifi connect 输出，按 R05-HW-01-002 记录延迟/吞吐/误差。
5. 注入 -ENODEV wlan0 absent 对应异常，确认 wlan0_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-002）。

主代码示例（R05-HW-01-002，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-HW-01-002 | RK3568 开发板 Wi-Fi/BLE 与以太网接口 | ch 1 / 20 MHz | GPIO23/wlan_pwr
ip link set wlan0 up
# wpa_cli status：连接 LabNet-518，wpa_supplicant 配置文件 /etc/wpa_supplicant.conf
wpa_cli -i wlan0 status | grep -E 'wpa_state|ssid|ip_address'
# 读回 cfg80211_ops/WPA_SUPPLICANT_CONF：iw dev wlan0 link 看 signal -80 dBm，失败查 -ENODEV wlan0 absent
iw dev wlan0 link || echo "case=R05-HW-01-002 -ENODEV wlan0 absent"
```

配套台架/网络检查命令（R05-HW-01-002，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-002 台架/网络检查：RK3568 开发板 Wi-Fi/BLE 与以太网接口 / 量产校准与测试点
# 期望：信道 1/20 MHz、10 dBm、RSSI -44.2 dBm；cfg80211_ops 读回与写入一致，GPIO23/wlan_pwr 电平/波形正常
# 若失败：先查 WPA_SUPPLICANT_CONF 状态位、-ENODEV wlan0 absent 与 -EOPNOTSUPP，再记录 SSID LabNet-518、信道 1（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-HW-01-002 batch=HW-01 topic=wifi pin=GPIO23/wlan_pwr tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


排障记录 R05-HW-01-002：RK3568 开发板 Wi-Fi/BLE 与以太网接口 在 量产校准与测试点 测试里出现 -ENODEV wlan0 absent，复现条件为 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm；工程师保存 WPA_SUPPLICANT_CONF 状态与 GPIO23/wlan_pwr 波形后，用最小系统排除外围，确认 wpa_cli status 返回被忽略；补上错误检查与重试后通过。

## 知识点 7：量产校准与测试点最终检查：RK3568 开发板 Wi-Fi/BLE 与以太网接口

把 RK3568 开发板 Wi-Fi/BLE 与以太网接口 交接给团队时，R05-HW-01-002 附上接线图、物料清单、固件版本、Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 版本与 2026-12-16 核验日期。归档 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 量产校准与测试点（R05-HW-01-002）时，把 GPIO23/wlan_pwr 波形、cfg80211_ops 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。

R05-HW-01-002 交付前逐项勾选：
- [ ] 确认 RK3568 开发板 Wi-Fi/BLE 与以太网接口 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-HW-01-002 已归档。
- [ ] 核对 R05-HW-01-002 的 GPIO23/wlan_pwr 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 cfg80211_ops 与 WPA_SUPPLICANT_CONF，确认 wpa_cli status 调用成功且无 -ENODEV wlan0 absent。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-002 的 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 与 20 MHz/72.2 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 100 ms。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 -EOPNOTSUPP 注入。
- [ ] 保存 R05-HW-01-002 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-002 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-002）：Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-HW-01-002）

以下链接用于把 R05-HW-01-002 中的 RK3568 开发板 Wi-Fi/BLE 与以太网接口 与 量产校准与测试点 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [HTTP 客户端 GET/POST 报文：重连退避与超时预算（验收）](/docs/software/r05-sw01-net-programming/081-mqtt-05-04-retry-timeout)（软件编程 · SW-01）
- [深化：l6 系统级协议栈与 RTOS：测量仪器与判据](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-156)（课程路线 · CR-01）
- [STM32G0/G4 + SPI Wi-Fi 模组：中断/DMA 与收发描述符（认证）](/docs/chips/r05-ch01-stm32-network/020-wifi-05-07-irq-dma-desc)（芯片专栏 · CH-01）
- 原页互链：[深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）](/docs/hardware/hw-01-deepen/041-shenhua-obj04-asp01)（同栏目基础页，R05 独立深化对应原页）
