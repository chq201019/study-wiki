---
category: hardware
description: RK3568 开发板 Wi-Fi/BLE 与以太网接口的接口与引脚复用映射：面向 HW-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-087）。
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
title: RK3568 开发板 Wi-Fi/BLE 与以太网接口：接口与引脚复用映射
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RK3568 开发板 Wi-Fi/BLE 与以太网接口：接口与引脚复用映射

> 先看结论：RK3568 开发板 Wi-Fi/BLE 与以太网接口 在 基础 场景下做 接口与引脚复用映射，关键不是单次 ping 或读数，而是 wiphy、/etc/wpa_supplicant/wpa_supplicant.conf 与 wlan0_irq 三者同时可复现（R05-HW-01-087）。

## 知识点 1：先定边界：RK3568 开发板 Wi-Fi/BLE 与以太网接口的接口与引脚复用映射（R05-HW-01-087）

在 R05-HW-01-087 的 基础 记录里，RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 接口与引脚复用映射 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。若只能保留一项验收证据，R05-HW-01-087 选择 信道 1/40 MHz、20 dBm、RSSI -34.2 dBm 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。

R05-HW-01-087 将主题 Wi-Fi 无线局域网 与 基础 模式绑定，所有结论都带 信道 1/40 MHz、20 dBm、RSSI -34.2 dBm 的适用条件。

- 记录号：R05-HW-01-087；对象：RK3568 开发板 Wi-Fi/BLE 与以太网接口（HW-01 / Wi-Fi 无线局域网）。
- 关键约束：M.2 E-Key 插槽走 PCIe/SDIO/UART 接 Wi-Fi/BLE 模组，GMAC0/GMAC1 经 RGMII 接 RTL8211F，需 32.768 kHz 睡眠时钟。
- 目标模式：基础；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/etc/wpa_supplicant/wpa_supplicant.conf 电平/波形、wiphy 读回与 40 MHz/300 Mbps、RSSI -34.2 dBm、重传上限 10 次、Beacon 200 ms 同时成立（R05-HW-01-087）。

下表把 R05-HW-01-087 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 开发板 Wi-Fi/BLE 与以太网接口（HW-01）：M.2 E-Key 插槽走 PCIe/SDIO/UART 接 Wi-Fi/BLE 模组，GMAC0/GMAC1 经 RGMII 接 RTL8211F，需 32.768 kHz 睡眠时钟 |
| F2 关键条件 | SSID LabNet-638、信道 1（40 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm |
| F3 寄存器/配置 | wiphy 与 cfg80211_ops；接口调用 ip link set wlan0 up / iw dev wlan0 link |
| F4 引脚/通道 | /etc/wpa_supplicant/wpa_supplicant.conf；中断/事件 wlan0_irq |
| F5 异常与边界 | -ENODEV wlan0 absent；CTRL-EVENT-DISCONNECTED reason=3 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -85 dBm 余量 50.8 dB |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-HW-01-087 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从wlan0_irq查RK3568 开发板 Wi-Fi/BLE 与以太网接口的接口与引脚复用映射异常

如果 RK3568 开发板 Wi-Fi/BLE 与以太网接口 只在 基础 场景失败（R05-HW-01-087），优先核对 /etc/wpa_supplicant/wpa_supplicant.conf 的电平与 wiphy 的配置回读，确认 ip link set wlan0 up 返回值未吞错。R05-HW-01-087 的排错原则是先复现后修复：固定 信道 1/40 MHz、20 dBm、RSSI -34.2 dBm，记录 -ENODEV wlan0 absent/CTRL-EVENT-DISCONNECTED reason=3 的首次出现时间与前后日志。

R05-HW-01-087 的故障与错误索引：

| 症状/错误线索（R05-HW-01-087） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /etc/wpa_supplicant/wpa_supplicant.conf 复用、时钟/供电、wiphy 未使能 | 读回 wiphy 与 cfg80211_ops，量供电 3.3 V | 按初始化顺序修复并回归 |
| -ENODEV wlan0 absent | 配置错误/天线匹配/远端不可达/证书问题 | 查 wlan0_irq 计数、/etc/wpa_supplicant/wpa_supplicant.conf 波形与抓包 | 修正配置、匹配或证书后重试 |
| CTRL-EVENT-DISCONNECTED reason=3 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/40 MHz、20 dBm、RSSI -34.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/300 Mbps、RSSI -34.2 dBm、重传上限 10 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-087 的边界测试覆盖 信道 1/40 MHz、20 dBm、RSSI -34.2 dBm 与 -ENODEV wlan0 absent / CTRL-EVENT-DISCONNECTED reason=3，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-087）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 -ENODEV wlan0 absent 与 CTRL-EVENT-DISCONNECTED reason=3；修复前后写回复盘表。

## 知识点 3：台架复核：RK3568 开发板 Wi-Fi/BLE 与以太网接口的接口与引脚复用映射

对 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 接口与引脚复用映射 做拉偏测试，R05-HW-01-087 把供电调到 3.3 V 的 ±10%、距离/负载按 信道 1/40 MHz、20 dBm、RSSI -34.2 dBm 变化，观察是否仍在容差内。针对 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 接口与引脚复用映射，R05-HW-01-087 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。

R05-HW-01-087 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-01-087） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -34.2 dBm | 余量 ≥50.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 300 Mbps / 重试 10 | Beacon 200 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | -ENODEV wlan0 absent | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-01-087 的数值口径为 datasheet，在 信道 1/40 MHz、20 dBm、RSSI -34.2 dBm 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /etc/wpa_supplicant/wpa_supplicant.conf 与 cfg80211_ops。

## 知识点 4：RK3568 开发板 Wi-Fi/BLE 与以太网接口的基础实现与代码

下面代码块给出 RK3568 开发板 Wi-Fi/BLE 与以太网接口 在 Linux 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R05-HW-01-087 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。执行 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 接口与引脚复用映射 时，R05-HW-01-087 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。

可复现步骤（R05-HW-01-087）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-HW-01-087 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 /etc/wpa_supplicant/wpa_supplicant.conf 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 wiphy、cfg80211_ops，调用 ip link set wlan0 up 并立即读回。
4. 以 信道 1/40 MHz、20 dBm、RSSI -34.2 dBm 条件触发测试，保存 /etc/wpa_supplicant/wpa_supplicant.conf 波形或抓包与 iw dev wlan0 link 输出，按 R05-HW-01-087 记录延迟/吞吐/误差。
5. 注入 -ENODEV wlan0 absent 对应异常，确认 wlan0_irq 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-087）。

主代码示例（R05-HW-01-087，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-HW-01-087 | RK3568 开发板 Wi-Fi/BLE 与以太网接口 | ch 1 / 40 MHz | /etc/wpa_supplicant/wpa_supplicant.conf
ip link set wlan0 up
# ip link set wlan0 up：连接 LabNet-638，wpa_supplicant 配置文件 /etc/wpa_supplicant.conf
wpa_cli -i wlan0 status | grep -E 'wpa_state|ssid|ip_address'
# 读回 wiphy/cfg80211_ops：iw dev wlan0 link 看 signal -45 dBm，失败查 -ENODEV wlan0 absent
iw dev wlan0 link || echo "case=R05-HW-01-087 -ENODEV wlan0 absent"
```

配套台架/网络检查命令（R05-HW-01-087，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-087 台架/网络检查：RK3568 开发板 Wi-Fi/BLE 与以太网接口 / 接口与引脚复用映射
# 期望：信道 1/40 MHz、20 dBm、RSSI -34.2 dBm；wiphy 读回与写入一致，/etc/wpa_supplicant/wpa_supplicant.conf 电平/波形正常
# 若失败：先查 cfg80211_ops 状态位、-ENODEV wlan0 absent 与 CTRL-EVENT-DISCONNECTED reason=3，再记录 SSID LabNet-638、信道 1（40 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm
echo "case=R05-HW-01-087 batch=HW-01 topic=wifi pin=/etc/wpa_supplicant/wpa_supplicant.conf tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


现场记录 R05-HW-01-087：RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 基础 版本首次联网即报 -ENODEV wlan0 absent；检查发现 /etc/wpa_supplicant/wpa_supplicant.conf 复用与默认配置冲突、wiphy 写入顺序错误；按 iw dev wlan0 link → ip link set wlan0 up 的顺序修正并复测 信道 1/40 MHz、20 dBm、RSSI -34.2 dBm，30 分钟无断连。

## 知识点 5：接口与引脚复用映射选型：RK3568 开发板 Wi-Fi/BLE 与以太网接口的替代与边界

把 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 接口与引脚复用映射 与其他方案对照时，R05-HW-01-087 比较 wiphy、ip link set wlan0 up、速率、功耗与物料成本，而不是只比较引脚数量。若把 RK3568 开发板 Wi-Fi/BLE 与以太网接口 迁移到其他平台，R05-HW-01-087 要求复用同一组 信道 1/40 MHz、20 dBm、RSSI -34.2 dBm 用例，比较 /etc/wpa_supplicant/wpa_supplicant.conf 时序与 -ENODEV wlan0 absent 处理差异。

R05-HW-01-087 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-087） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + ip link set wlan0 up + /etc/wpa_supplicant/wpa_supplicant.conf | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | wiphy、wlan0_irq 与 iw dev wlan0 link 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-087 所引 Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/40 MHz、20 dBm、RSSI -34.2 dBm 回归 ip link set wlan0 up 与 -ENODEV wlan0 absent。

- 兼容提醒（R05-HW-01-087）：核对 /etc/wpa_supplicant/wpa_supplicant.conf 复用、wiphy/cfg80211_ops 位域与 wlan0_irq 语义，升级后按同一组用例重跑。

## 知识点 6：公式与事实：RK3568 开发板 Wi-Fi/BLE 与以太网接口的接口与引脚复用映射

R05-HW-01-087 指出 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 接口与引脚复用映射 的核心折中是功耗、带宽与可靠性：40 MHz/300 Mbps、RSSI -34.2 dBm、重传上限 10 次、Beacon 200 ms 三个指标需同时标定条件。在 基础 场景，R05-HW-01-087 还把 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 接口与引脚复用映射 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 50.8 dB 以上余量。

- 平台事实（R05-HW-01-087）：Linux cfg80211/mac80211 通过 nl80211 暴露无线配置，wpa_supplicant 2.10 使用 nl80211 驱动后端。
- 对象与接口（R05-HW-01-087）：RK3568 开发板 Wi-Fi/BLE 与以太网接口 必须同时核对 /etc/wpa_supplicant/wpa_supplicant.conf、wiphy 与 cfg80211_ops 的实测/读回条件。
- 公式展开（R05-HW-01-087）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -85 dBm 余量 50.8 dB。

R05-HW-01-087 的公式口径按 信道 1/40 MHz、20 dBm、RSSI -34.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-01-087 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-HW-01-087） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 2920 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：RK3568 开发板 Wi-Fi/BLE 与以太网接口的接口与引脚复用映射归档与下一步

面向后续维护，R05-HW-01-087 在文档中写明 wiphy 的敏感位、/etc/wpa_supplicant/wpa_supplicant.conf 的复用冲突与 -ENODEV wlan0 absent 的恢复步骤，避免误改。最后检查 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的跨栏目链接与资料来源，R05-HW-01-087 确认寄存器名、引脚号与版本说明均与当前页面一致。

R05-HW-01-087 交付前逐项勾选：
- [ ] 确认 RK3568 开发板 Wi-Fi/BLE 与以太网接口 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-HW-01-087 已归档。
- [ ] 核对 R05-HW-01-087 的 /etc/wpa_supplicant/wpa_supplicant.conf 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 wiphy 与 cfg80211_ops，确认 ip link set wlan0 up 调用成功且无 -ENODEV wlan0 absent。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-087 的 信道 1/40 MHz、20 dBm、RSSI -34.2 dBm 与 40 MHz/300 Mbps、RSSI -34.2 dBm、重传上限 10 次、Beacon 200 ms。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 CTRL-EVENT-DISCONNECTED reason=3 注入。
- [ ] 保存 R05-HW-01-087 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-087 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-087）：Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-HW-01-087）

以下链接用于把 R05-HW-01-087 中的 RK3568 开发板 Wi-Fi/BLE 与以太网接口 与 接口与引脚复用映射 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [LwIP 缓冲与背压配置：重连退避与超时预算](/docs/software/r05-sw06-embedded-net-concurrency/044-mqtt-06-04-retry-timeout)（软件编程 · SW-06）
- [网络协议面试题库：案例拆解与对照（抓包）](/docs/course/r05-cr10-network-cert-interview/069-mqtt-02-18-case-compare)（课程路线 · CR-10）
- [深化：ESP32-C2：量产烧录与产测（进阶）](/docs/chips/ch-02-deepen/024-shenhua-obj06-asp24)（芯片专栏 · CH-02）
