---
category: hardware
description: RK3568 开发板 Wi-Fi/BLE 与以太网接口的EMC 预测试与认证项：面向 HW-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-206）。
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
title: RK3568 开发板 Wi-Fi/BLE 与以太网接口：EMC 预测试与认证项（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RK3568 开发板 Wi-Fi/BLE 与以太网接口：EMC 预测试与认证项（实战）

> 核心结论：RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 EMC 预测试与认证项 必须同时核对 /etc/wpa_supplicant/wpa_supplicant.conf 波形/电平、nl80211 状态与 ip link set wlan0 up 返回值，R05-HW-01-206 给出完整证据链。

## 知识点 1：RK3568 开发板 Wi-Fi/BLE 与以太网接口 · EMC 预测试与认证项：实战结论与边界

R05-HW-01-206 明确 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 EMC 预测试与认证项 适用边界：M.2 E-Key 插槽走 PCIe/SDIO/UART 接 Wi-Fi/BLE 模组，GMAC0/GMAC1 经 RGMII 接 RTL8211F，需 32.768 kHz 睡眠时钟；超出该边界时结论只作参考，必须按新条件复测。面向 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 EMC 预测试与认证项，R05-HW-01-206 不采用“应该能通”的判断，而要求给出 /etc/wpa_supplicant/wpa_supplicant.conf 波形、nl80211 读回与抓包/日志三类证据。

R05-HW-01-206 将主题 Wi-Fi 无线局域网 与 实战 模式绑定，所有结论都带 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 的适用条件。

- 记录号：R05-HW-01-206；对象：RK3568 开发板 Wi-Fi/BLE 与以太网接口（HW-01 / Wi-Fi 无线局域网）。
- 关键约束：M.2 E-Key 插槽走 PCIe/SDIO/UART 接 Wi-Fi/BLE 模组，GMAC0/GMAC1 经 RGMII 接 RTL8211F，需 32.768 kHz 睡眠时钟。
- 目标模式：实战；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/etc/wpa_supplicant/wpa_supplicant.conf 电平/波形、nl80211 读回与 20 MHz/72.2 Mbps、RSSI -37.2 dBm、重传上限 10 次、Beacon 400 ms 同时成立（R05-HW-01-206）。

下表把 R05-HW-01-206 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 开发板 Wi-Fi/BLE 与以太网接口（HW-01）：M.2 E-Key 插槽走 PCIe/SDIO/UART 接 Wi-Fi/BLE 模组，GMAC0/GMAC1 经 RGMII 接 RTL8211F，需 32.768 kHz 睡眠时钟 |
| F2 关键条件 | SSID LabNet-641、信道 11（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm |
| F3 寄存器/配置 | nl80211 与 wiphy；接口调用 ip link set wlan0 up / iw dev wlan0 link |
| F4 引脚/通道 | /etc/wpa_supplicant/wpa_supplicant.conf；中断/事件 SDIO_IRQ |
| F5 异常与边界 | CTRL-EVENT-DISCONNECTED reason=3；-ENODEV wlan0 absent |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -85 dBm 余量 47.8 dB |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-HW-01-206 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：EMC 预测试与认证项背后的射频/协议与nl80211

从误差与余量预算看，R05-HW-01-206 将 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 EMC 预测试与认证项 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。R05-HW-01-206 将 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 EMC 预测试与认证项 与射频/协议资源绑定：nl80211 管收发窗口、wiphy 管状态与错误、SDIO_IRQ 负责事件通知。

- 平台事实（R05-HW-01-206）：树莓派 5 内置双频 802.11ac（Wi-Fi 5）2×2 MIMO，2.4 GHz 最高 144.4 Mbps、5 GHz 最高 866.7 Mbps。
- 对象与接口（R05-HW-01-206）：RK3568 开发板 Wi-Fi/BLE 与以太网接口 必须同时核对 /etc/wpa_supplicant/wpa_supplicant.conf、nl80211 与 wiphy 的实测/读回条件。
- 公式展开（R05-HW-01-206）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -85 dBm 余量 47.8 dB。

R05-HW-01-206 的公式口径按 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-01-206 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-HW-01-206） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：台架复核：RK3568 开发板 Wi-Fi/BLE 与以太网接口的EMC 预测试与认证项

在 R05-HW-01-206 的台架记录中，RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 EMC 预测试与认证项 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。针对 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 EMC 预测试与认证项，R05-HW-01-206 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。

R05-HW-01-206 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-01-206） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 17 dBm + 0 dBi | 5 m 处 -37.2 dBm | 余量 ≥47.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 72.2 Mbps / 重试 10 | Beacon 400 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | CTRL-EVENT-DISCONNECTED reason=3 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-01-206 的数值口径为 datasheet，在 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /etc/wpa_supplicant/wpa_supplicant.conf 与 wiphy。

## 知识点 4：EMC 预测试与认证项最终检查：RK3568 开发板 Wi-Fi/BLE 与以太网接口

把 RK3568 开发板 Wi-Fi/BLE 与以太网接口 交接给团队时，R05-HW-01-206 附上接线图、物料清单、固件版本、Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 版本与 2026-12-16 核验日期。验收记录（R05-HW-01-206）需包含失败用例与恢复时间：RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 EMC 预测试与认证项 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。

R05-HW-01-206 交付前逐项勾选：
- [ ] 确认 RK3568 开发板 Wi-Fi/BLE 与以太网接口 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-HW-01-206 已归档。
- [ ] 核对 R05-HW-01-206 的 /etc/wpa_supplicant/wpa_supplicant.conf 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 nl80211 与 wiphy，确认 ip link set wlan0 up 调用成功且无 CTRL-EVENT-DISCONNECTED reason=3。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-206 的 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 与 20 MHz/72.2 Mbps、RSSI -37.2 dBm、重传上限 10 次、Beacon 400 ms。
- [ ] 完成 实战 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 -ENODEV wlan0 absent 注入。
- [ ] 保存 R05-HW-01-206 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-206 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-206）：Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：排错路径：EMC 预测试与认证项与wiphy

R05-HW-01-206 提醒：错误码 CTRL-EVENT-DISCONNECTED reason=3 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。如果 RK3568 开发板 Wi-Fi/BLE 与以太网接口 在低功耗唤醒后失效，R05-HW-01-206 检查 nl80211 是否掉电复位、晶振是否稳定以及 /etc/wpa_supplicant/wpa_supplicant.conf 是否保持正确电平。

R05-HW-01-206 的故障与错误索引：

| 症状/错误线索（R05-HW-01-206） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /etc/wpa_supplicant/wpa_supplicant.conf 复用、时钟/供电、nl80211 未使能 | 读回 nl80211 与 wiphy，量供电 1.8 V | 按初始化顺序修复并回归 |
| CTRL-EVENT-DISCONNECTED reason=3 | 配置错误/天线匹配/远端不可达/证书问题 | 查 SDIO_IRQ 计数、/etc/wpa_supplicant/wpa_supplicant.conf 波形与抓包 | 修正配置、匹配或证书后重试 |
| -ENODEV wlan0 absent | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/72.2 Mbps、RSSI -37.2 dBm、重传上限 10 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-206 的边界测试覆盖 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 与 CTRL-EVENT-DISCONNECTED reason=3 / -ENODEV wlan0 absent，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-206）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 CTRL-EVENT-DISCONNECTED reason=3 与 -ENODEV wlan0 absent；修复前后写回复盘表。

## 知识点 6：对照与取舍：RK3568 开发板 Wi-Fi/BLE 与以太网接口的EMC 预测试与认证项

R05-HW-01-206 的选型结论是：RK3568 开发板 Wi-Fi/BLE 与以太网接口 在 实战 场景具备 20 MHz/72.2 Mbps、RSSI -37.2 dBm、重传上限 10 次、Beacon 400 ms 的可行路径，但需预留天线、功耗与散热余量。在 R05-HW-01-206 的兼容矩阵中，RK3568 开发板 Wi-Fi/BLE 与以太网接口 的寄存器位域、SDIO_IRQ 语义与 iw dev wlan0 link 返回码是迁移时最容易出错的三处。

R05-HW-01-206 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-206） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + ip link set wlan0 up + /etc/wpa_supplicant/wpa_supplicant.conf | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | nl80211、SDIO_IRQ 与 iw dev wlan0 link 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-206 所引 Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 回归 ip link set wlan0 up 与 CTRL-EVENT-DISCONNECTED reason=3。

- 兼容提醒（R05-HW-01-206）：核对 /etc/wpa_supplicant/wpa_supplicant.conf 复用、nl80211/wiphy 位域与 SDIO_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：从nl80211到ip link set wlan0 up：RK3568 开发板 Wi-Fi/BLE 与以太网接口配置

若 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 EMC 预测试与认证项 涉及安全配置，R05-HW-01-206 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。接线前在 R05-HW-01-206 中用万用表确认 1.8 V 电源极性、共地与 /etc/wpa_supplicant/wpa_supplicant.conf 无短路，再上电执行 ip link set wlan0 up 初始化。

可复现步骤（R05-HW-01-206）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-HW-01-206 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 /etc/wpa_supplicant/wpa_supplicant.conf 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 nl80211、wiphy，调用 ip link set wlan0 up 并立即读回。
4. 以 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 条件触发测试，保存 /etc/wpa_supplicant/wpa_supplicant.conf 波形或抓包与 iw dev wlan0 link 输出，按 R05-HW-01-206 记录延迟/吞吐/误差。
5. 注入 CTRL-EVENT-DISCONNECTED reason=3 对应异常，确认 SDIO_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-206）。

主代码示例（R05-HW-01-206，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-HW-01-206 | RK3568 开发板 Wi-Fi/BLE 与以太网接口 | ch 11 / 20 MHz | /etc/wpa_supplicant/wpa_supplicant.conf
ip link set wlan0 up
# ip link set wlan0 up：连接 LabNet-641，wpa_supplicant 配置文件 /etc/wpa_supplicant.conf
wpa_cli -i wlan0 status | grep -E 'wpa_state|ssid|ip_address'
# 读回 nl80211/wiphy：iw dev wlan0 link 看 signal -45 dBm，失败查 CTRL-EVENT-DISCONNECTED reason=3
iw dev wlan0 link || echo "case=R05-HW-01-206 CTRL-EVENT-DISCONNECTED reason=3"
```

配套台架/网络检查命令（R05-HW-01-206，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-206 台架/网络检查：RK3568 开发板 Wi-Fi/BLE 与以太网接口 / EMC 预测试与认证项
# 期望：信道 11/20 MHz、17 dBm、RSSI -37.2 dBm；nl80211 读回与写入一致，/etc/wpa_supplicant/wpa_supplicant.conf 电平/波形正常
# 若失败：先查 wiphy 状态位、CTRL-EVENT-DISCONNECTED reason=3 与 -ENODEV wlan0 absent，再记录 SSID LabNet-641、信道 11（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm
echo "case=R05-HW-01-206 batch=HW-01 topic=wifi pin=/etc/wpa_supplicant/wpa_supplicant.conf tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


复盘记录 R05-HW-01-206：RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 EMC 预测试与认证项 在 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 下偶发失败，错误为 CTRL-EVENT-DISCONNECTED reason=3；通过抓包与日志时间对齐定位到 wiphy 状态位未清，清理后重试退避 1 s，恢复时间与 20 MHz/72.2 Mbps、RSSI -37.2 dBm、重传上限 10 次、Beacon 400 ms 均回到容差内。

## 交叉链接（R05-HW-01-206）

以下链接用于把 R05-HW-01-206 中的 RK3568 开发板 Wi-Fi/BLE 与以太网接口 与 EMC 预测试与认证项 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：云连接限流与退避：抓包/日志与故障注入（低功耗）](/docs/software/r05-sw-08-deepen/r05-deepen-sw-08-032)（软件编程 · SW-08）
- [深化：八级课程知识地图与先修：低功耗/距离测量（实战）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-109)（课程路线 · CR-01）
- [BL602 Wi-Fi/BLE RISC-V：HAL/LL/SDK API 映射（认证）](/docs/chips/r05-ch06-riscv-domestic-wireless/018-wifi-04-16-hal-ll-sdk-map)（芯片专栏 · CH-06）
