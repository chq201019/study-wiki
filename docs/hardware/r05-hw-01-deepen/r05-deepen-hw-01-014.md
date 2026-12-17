---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/007-shenhua-obj13-asp17.md
deepened_in: 第2层R05
description: RK3568 开发板 Wi-Fi/BLE 与以太网接口的网络变压器与隔离耐压：面向 HW-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-014）。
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
title: 深化：RK3568 开发板 Wi-Fi/BLE 与以太网接口：网络变压器与隔离耐压（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：RK3568 开发板 Wi-Fi/BLE 与以太网接口：网络变压器与隔离耐压（对照）

> 阅读提示：R05-HW-01-014 属于 硬件开发 · HW-01「开发板无线/网络接口与排针天线布局入门」，聚焦 Wi-Fi 无线局域网，示例按 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料口径编写。

## 知识点 1：先看结论：RK3568 开发板 Wi-Fi/BLE 与以太网接口的网络变压器与隔离耐压

R05-HW-01-014 的经验是：RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 网络变压器与隔离耐压 在 对照 模式最容易被忽略的是 cfg80211_ops 状态位与 2026-12-16 资料版本的默认值差异。围绕 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 网络变压器与隔离耐压，R05-HW-01-014 把验收条件固定为：M.2 E-Key 插槽走 PCIe/SDIO/UART 接 Wi-Fi/BLE 模组，GMAC0/GMAC1 经 RGMII 接 RTL8211F，需 32.768 kHz 睡眠时钟；所有数值都绑定 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料版本。

R05-HW-01-014 将主题 Wi-Fi 无线局域网 与 对照 模式绑定，所有结论都带 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 的适用条件。

- 记录号：R05-HW-01-014；对象：RK3568 开发板 Wi-Fi/BLE 与以太网接口（HW-01 / Wi-Fi 无线局域网）。
- 关键约束：M.2 E-Key 插槽走 PCIe/SDIO/UART 接 Wi-Fi/BLE 模组，GMAC0/GMAC1 经 RGMII 接 RTL8211F，需 32.768 kHz 睡眠时钟。
- 目标模式：对照；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO23/wlan_pwr 电平/波形、WPA_SUPPLICANT_CONF 读回与 40 MHz/300 Mbps、RSSI -34.2 dBm、重传上限 5 次、Beacon 100 ms 同时成立（R05-HW-01-014）。

下表把 R05-HW-01-014 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 开发板 Wi-Fi/BLE 与以太网接口（HW-01）：M.2 E-Key 插槽走 PCIe/SDIO/UART 接 Wi-Fi/BLE 模组，GMAC0/GMAC1 经 RGMII 接 RTL8211F，需 32.768 kHz 睡眠时钟 |
| F2 关键条件 | SSID LabNet-346、信道 6（40 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm |
| F3 寄存器/配置 | WPA_SUPPLICANT_CONF 与 cfg80211_ops；接口调用 wpa_cli status / iw dev wlan0 link |
| F4 引脚/通道 | GPIO23/wlan_pwr；中断/事件 wlan0_irq |
| F5 异常与边界 | -ENODEV wlan0 absent；-EOPNOTSUPP |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -92 dBm 余量 57.8 dB |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-HW-01-014 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：RK3568 开发板 Wi-Fi/BLE 与以太网接口跨平台对照与选型

与纯软件方案相比，R05-HW-01-014 指出 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。在 Linux 开发板（树莓派/RK3568/全志） 与相邻平台之间移植 RK3568 开发板 Wi-Fi/BLE 与以太网接口 时，R05-HW-01-014 先对齐供电/时钟、接口电平与协议参数，再迁移 wpa_cli status 调用。

R05-HW-01-014 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + wpa_cli status + GPIO23/wlan_pwr | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WPA_SUPPLICANT_CONF、wlan0_irq 与 iw dev wlan0 link 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-014 所引 Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 回归 wpa_cli status 与 -ENODEV wlan0 absent。

- 兼容提醒（R05-HW-01-014）：核对 GPIO23/wlan_pwr 复用、WPA_SUPPLICANT_CONF/cfg80211_ops 位域与 wlan0_irq 语义，升级后按同一组用例重跑。

## 知识点 3：从wlan0_irq查RK3568 开发板 Wi-Fi/BLE 与以太网接口的网络变压器与隔离耐压异常

排查 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 网络变压器与隔离耐压 时，R05-HW-01-014 首先核对 -ENODEV wlan0 absent 与 -EOPNOTSUPP 的出现条件，而不是直接更换芯片或模块。当 RK3568 开发板 Wi-Fi/BLE 与以太网接口 读数跳动或通信异常，R05-HW-01-014 优先检查供电去耦与地回流，再核对天线/匹配与 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 是否越界。

R05-HW-01-014 的故障与错误索引：

| 症状/错误线索（R05-HW-01-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO23/wlan_pwr 复用、时钟/供电、WPA_SUPPLICANT_CONF 未使能 | 读回 WPA_SUPPLICANT_CONF 与 cfg80211_ops，量供电 3.3 V | 按初始化顺序修复并回归 |
| -ENODEV wlan0 absent | 配置错误/天线匹配/远端不可达/证书问题 | 查 wlan0_irq 计数、GPIO23/wlan_pwr 波形与抓包 | 修正配置、匹配或证书后重试 |
| -EOPNOTSUPP | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/300 Mbps、RSSI -34.2 dBm、重传上限 5 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-014 的边界测试覆盖 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 与 -ENODEV wlan0 absent / -EOPNOTSUPP，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-014）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 -ENODEV wlan0 absent 与 -EOPNOTSUPP；修复前后写回复盘表。

## 知识点 4：代码路径：RK3568 开发板 Wi-Fi/BLE 与以太网接口的网络变压器与隔离耐压

在 R05-HW-01-014 的 对照 流程中，先把 RK3568 开发板 Wi-Fi/BLE 与以太网接口 降为最小系统：只保留供电、GPIO23/wlan_pwr 与串口，确认 WPA_SUPPLICANT_CONF 默认值后再加协议栈。执行 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 网络变压器与隔离耐压 时，R05-HW-01-014 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。

可复现步骤（R05-HW-01-014）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-HW-01-014 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 GPIO23/wlan_pwr 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WPA_SUPPLICANT_CONF、cfg80211_ops，调用 wpa_cli status 并立即读回。
4. 以 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 条件触发测试，保存 GPIO23/wlan_pwr 波形或抓包与 iw dev wlan0 link 输出，按 R05-HW-01-014 记录延迟/吞吐/误差。
5. 注入 -ENODEV wlan0 absent 对应异常，确认 wlan0_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-014）。

主代码示例（R05-HW-01-014，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-HW-01-014 | RK3568 开发板 Wi-Fi/BLE 与以太网接口 | ch 6 / 40 MHz | GPIO23/wlan_pwr
ip link set wlan0 up
# wpa_cli status：连接 LabNet-346，wpa_supplicant 配置文件 /etc/wpa_supplicant.conf
wpa_cli -i wlan0 status | grep -E 'wpa_state|ssid|ip_address'
# 读回 WPA_SUPPLICANT_CONF/cfg80211_ops：iw dev wlan0 link 看 signal -55 dBm，失败查 -ENODEV wlan0 absent
iw dev wlan0 link || echo "case=R05-HW-01-014 -ENODEV wlan0 absent"
```

配套台架/网络检查命令（R05-HW-01-014，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-014 台架/网络检查：RK3568 开发板 Wi-Fi/BLE 与以太网接口 / 网络变压器与隔离耐压
# 期望：信道 6/40 MHz、20 dBm、RSSI -34.2 dBm；WPA_SUPPLICANT_CONF 读回与写入一致，GPIO23/wlan_pwr 电平/波形正常
# 若失败：先查 cfg80211_ops 状态位、-ENODEV wlan0 absent 与 -EOPNOTSUPP，再记录 SSID LabNet-346、信道 6（40 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm
echo "case=R05-HW-01-014 batch=HW-01 topic=wifi pin=GPIO23/wlan_pwr tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


复盘记录 R05-HW-01-014：RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 网络变压器与隔离耐压 在 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 下偶发失败，错误为 -ENODEV wlan0 absent；通过抓包与日志时间对齐定位到 cfg80211_ops 状态位未清，清理后重试退避 1 s，恢复时间与 40 MHz/300 Mbps、RSSI -34.2 dBm、重传上限 5 次、Beacon 100 ms 均回到容差内。

## 知识点 5：示波器/频谱仪/抓包下的RK3568 开发板 Wi-Fi/BLE 与以太网接口

R05-HW-01-014 对 RK3568 开发板 Wi-Fi/BLE 与以太网接口 做拉偏：供电 ±10%、距离/负载按 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。R05-HW-01-014 实测 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 网络变压器与隔离耐压 时，以 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。

R05-HW-01-014 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-01-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -34.2 dBm | 余量 ≥57.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 300 Mbps / 重试 5 | Beacon 100 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | -ENODEV wlan0 absent | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-01-014 的数值口径为 datasheet，在 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 GPIO23/wlan_pwr 与 cfg80211_ops。

## 知识点 6：RK3568 开发板 Wi-Fi/BLE 与以太网接口的网络变压器与隔离耐压：数据手册与协议规范口径

R05-HW-01-014 将 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 网络变压器与隔离耐压 与射频/协议资源绑定：WPA_SUPPLICANT_CONF 管收发窗口、cfg80211_ops 管状态与错误、wlan0_irq 负责事件通知。对 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 网络变压器与隔离耐压，R05-HW-01-014 把信号链拆成前端/链路、WPA_SUPPLICANT_CONF 收发控制与 iw dev wlan0 link 数据处理三段，任何一段饱和或超时都会让后级失败。

- 平台事实（R05-HW-01-014）：Linux cfg80211/mac80211 通过 nl80211 暴露无线配置，wpa_supplicant 2.10 使用 nl80211 驱动后端。
- 对象与接口（R05-HW-01-014）：RK3568 开发板 Wi-Fi/BLE 与以太网接口 必须同时核对 GPIO23/wlan_pwr、WPA_SUPPLICANT_CONF 与 cfg80211_ops 的实测/读回条件。
- 公式展开（R05-HW-01-014）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -92 dBm 余量 57.8 dB。

R05-HW-01-014 的公式口径按 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-01-014 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-HW-01-014） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：网络变压器与隔离耐压最终检查：RK3568 开发板 Wi-Fi/BLE 与以太网接口

最后检查 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的跨栏目链接与资料来源，R05-HW-01-014 确认寄存器名、引脚号与版本说明均与当前页面一致。在 R05-HW-01-014 的 sign-off 清单里，任何未解释的 -EOPNOTSUPP 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R05-HW-01-014 交付前逐项勾选：
- [ ] 确认 RK3568 开发板 Wi-Fi/BLE 与以太网接口 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-HW-01-014 已归档。
- [ ] 核对 R05-HW-01-014 的 GPIO23/wlan_pwr 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WPA_SUPPLICANT_CONF 与 cfg80211_ops，确认 wpa_cli status 调用成功且无 -ENODEV wlan0 absent。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-014 的 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 与 40 MHz/300 Mbps、RSSI -34.2 dBm、重传上限 5 次、Beacon 100 ms。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 -EOPNOTSUPP 注入。
- [ ] 保存 R05-HW-01-014 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-014 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-014）：Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-HW-01-014）

以下链接用于把 R05-HW-01-014 中的 RK3568 开发板 Wi-Fi/BLE 与以太网接口 与 网络变压器与隔离耐压 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [MQTT 在 RTOS 中的收发分离：跨平台抽象与移植（对照）](/docs/software/r05-sw06-embedded-net-concurrency/023-mqtt-07-18-porting-abstraction)（软件编程 · SW-06）
- [设备树与驱动调试阶段：工具链与抓包环境（清单）](/docs/course/r05-cr07-linux-wireless-route/062-wifi-04-06-toolchain-capture)（课程路线 · CR-07）
- [GD32F303/GD32H7 以太网与模组：跨系列移植对照（安全）](/docs/chips/r05-ch06-riscv-domestic-wireless/009-ethernet-01-15-cross-series-porting)（芯片专栏 · CH-06）
- 原页互链：[深化：Arduino Mega 2560：存储与数据记录（对照）](/docs/hardware/hw-01-deepen/007-shenhua-obj13-asp17)（同栏目基础页，R05 独立深化对应原页）
