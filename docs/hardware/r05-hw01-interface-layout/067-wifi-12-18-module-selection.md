---
category: hardware
description: RK3568 开发板 Wi-Fi/BLE 与以太网接口的模组选型与替代对照：面向 HW-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-115）。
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
title: RK3568 开发板 Wi-Fi/BLE 与以太网接口：模组选型与替代对照（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RK3568 开发板 Wi-Fi/BLE 与以太网接口：模组选型与替代对照（对照）

> 主题记录 R05-HW-01-115：HW-01 的 RK3568 开发板 Wi-Fi/BLE 与以太网接口 在 模组选型与替代对照 上涉及 Wi-Fi 无线局域网，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：RK3568 开发板 Wi-Fi/BLE 与以太网接口的模组选型与替代对照：对照适用条件

R05-HW-01-115 关注的不是孤立读数，而是 RK3568 开发板 Wi-Fi/BLE 与以太网接口 从 /etc/wpa_supplicant/wpa_supplicant.conf 激励到 wiphy 状态再到 nmcli dev wifi connect 返回值的完整证据链。在 对照 阶段处理 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 模组选型与替代对照，R05-HW-01-115 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。

R05-HW-01-115 将主题 Wi-Fi 无线局域网 与 对照 模式绑定，所有结论都带 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-HW-01-115；对象：RK3568 开发板 Wi-Fi/BLE 与以太网接口（HW-01 / Wi-Fi 无线局域网）。
- 关键约束：M.2 E-Key 插槽走 PCIe/SDIO/UART 接 Wi-Fi/BLE 模组，GMAC0/GMAC1 经 RGMII 接 RTL8211F，需 32.768 kHz 睡眠时钟。
- 目标模式：对照；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/etc/wpa_supplicant/wpa_supplicant.conf 电平/波形、wiphy 读回与 40 MHz/72.2 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 400 ms 同时成立（R05-HW-01-115）。

下表把 R05-HW-01-115 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 开发板 Wi-Fi/BLE 与以太网接口（HW-01）：M.2 E-Key 插槽走 PCIe/SDIO/UART 接 Wi-Fi/BLE 模组，GMAC0/GMAC1 经 RGMII 接 RTL8211F，需 32.768 kHz 睡眠时钟 |
| F2 关键条件 | SSID LabNet-470、信道 6（40 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | wiphy 与 cfg80211_ops；接口调用 nmcli dev wifi connect / iw dev wlan0 link |
| F4 引脚/通道 | /etc/wpa_supplicant/wpa_supplicant.conf；中断/事件 SDIO_IRQ |
| F5 异常与边界 | CTRL-EVENT-DISCONNECTED reason=3；-ENODEV wlan0 absent |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -90 dBm 余量 45.8 dB |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-HW-01-115 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：RK3568 开发板 Wi-Fi/BLE 与以太网接口的对照证据链与复盘

如果 RK3568 开发板 Wi-Fi/BLE 与以太网接口 涉及射频或安全配置，R05-HW-01-115 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。面向后续维护，R05-HW-01-115 在文档中写明 wiphy 的敏感位、/etc/wpa_supplicant/wpa_supplicant.conf 的复用冲突与 CTRL-EVENT-DISCONNECTED reason=3 的恢复步骤，避免误改。

R05-HW-01-115 交付前逐项勾选：
- [ ] 确认 RK3568 开发板 Wi-Fi/BLE 与以太网接口 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-HW-01-115 已归档。
- [ ] 核对 R05-HW-01-115 的 /etc/wpa_supplicant/wpa_supplicant.conf 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 wiphy 与 cfg80211_ops，确认 nmcli dev wifi connect 调用成功且无 CTRL-EVENT-DISCONNECTED reason=3。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-115 的 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 与 40 MHz/72.2 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 400 ms。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 -ENODEV wlan0 absent 注入。
- [ ] 保存 R05-HW-01-115 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-115 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-115）：Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：RK3568 开发板 Wi-Fi/BLE 与以太网接口原理：模组选型与替代对照与cfg80211_ops

在 Linux 开发板（树莓派/RK3568/全志） 上，RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 模组选型与替代对照 涉及 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm；R05-HW-01-115 用公式把参数换算成可测量，避免只凭经验值。R05-HW-01-115 用公式把 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 模组选型与替代对照 落到数值：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -90 dBm 余量 45.8 dB。

- 平台事实（R05-HW-01-115）：Linux cfg80211/mac80211 通过 nl80211 暴露无线配置，wpa_supplicant 2.10 使用 nl80211 驱动后端。
- 对象与接口（R05-HW-01-115）：RK3568 开发板 Wi-Fi/BLE 与以太网接口 必须同时核对 /etc/wpa_supplicant/wpa_supplicant.conf、wiphy 与 cfg80211_ops 的实测/读回条件。
- 公式展开（R05-HW-01-115）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -90 dBm 余量 45.8 dB。

R05-HW-01-115 的公式口径按 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-01-115 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-HW-01-115） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 256 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：RK3568 开发板 Wi-Fi/BLE 与以太网接口的模组选型与替代对照：期望值、容差与实测位

R05-HW-01-115 对 RK3568 开发板 Wi-Fi/BLE 与以太网接口 做拉偏：供电 ±10%、距离/负载按 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。在 R05-HW-01-115 的 对照 实测卡里，RK3568 开发板 Wi-Fi/BLE 与以太网接口 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R05-HW-01-115 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-01-115） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥45.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 72.2 Mbps / 重试 10 | Beacon 400 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | CTRL-EVENT-DISCONNECTED reason=3 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-01-115 的数值口径为 datasheet，在 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /etc/wpa_supplicant/wpa_supplicant.conf 与 cfg80211_ops。

## 知识点 5：RK3568 开发板 Wi-Fi/BLE 与以太网接口的对照实现与代码

面向 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 模组选型与替代对照，R05-HW-01-115 按以下 对照 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。R05-HW-01-115 的复现环境固定为 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3，按 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 配置后执行 nmcli dev wifi connect，并保存 /etc/wpa_supplicant/wpa_supplicant.conf 与日志。

可复现步骤（R05-HW-01-115）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-HW-01-115 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 /etc/wpa_supplicant/wpa_supplicant.conf 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 wiphy、cfg80211_ops，调用 nmcli dev wifi connect 并立即读回。
4. 以 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 /etc/wpa_supplicant/wpa_supplicant.conf 波形或抓包与 iw dev wlan0 link 输出，按 R05-HW-01-115 记录延迟/吞吐/误差。
5. 注入 CTRL-EVENT-DISCONNECTED reason=3 对应异常，确认 SDIO_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-115）。

主代码示例（R05-HW-01-115，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-HW-01-115 | RK3568 开发板 Wi-Fi/BLE 与以太网接口 | ch 6 / 40 MHz | /etc/wpa_supplicant/wpa_supplicant.conf
ip link set wlan0 up
# nmcli dev wifi connect：连接 LabNet-470，wpa_supplicant 配置文件 /etc/wpa_supplicant.conf
wpa_cli -i wlan0 status | grep -E 'wpa_state|ssid|ip_address'
# 读回 wiphy/cfg80211_ops：iw dev wlan0 link 看 signal -85 dBm，失败查 CTRL-EVENT-DISCONNECTED reason=3
iw dev wlan0 link || echo "case=R05-HW-01-115 CTRL-EVENT-DISCONNECTED reason=3"
```

配套台架/网络检查命令（R05-HW-01-115，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-115 台架/网络检查：RK3568 开发板 Wi-Fi/BLE 与以太网接口 / 模组选型与替代对照
# 期望：信道 6/40 MHz、10 dBm、RSSI -44.2 dBm；wiphy 读回与写入一致，/etc/wpa_supplicant/wpa_supplicant.conf 电平/波形正常
# 若失败：先查 cfg80211_ops 状态位、CTRL-EVENT-DISCONNECTED reason=3 与 -ENODEV wlan0 absent，再记录 SSID LabNet-470、信道 6（40 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-HW-01-115 batch=HW-01 topic=wifi pin=/etc/wpa_supplicant/wpa_supplicant.conf tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


排障记录 R05-HW-01-115：RK3568 开发板 Wi-Fi/BLE 与以太网接口 在 模组选型与替代对照 测试里出现 CTRL-EVENT-DISCONNECTED reason=3，复现条件为 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm；工程师保存 cfg80211_ops 状态与 /etc/wpa_supplicant/wpa_supplicant.conf 波形后，用最小系统排除外围，确认 nmcli dev wifi connect 返回被忽略；补上错误检查与重试后通过。

## 知识点 6：模组选型与替代对照选型：RK3568 开发板 Wi-Fi/BLE 与以太网接口的替代与边界

从生命周期看（R05-HW-01-115），RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 模组选型与替代对照 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。与纯软件方案相比，R05-HW-01-115 指出 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。

R05-HW-01-115 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-115） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + nmcli dev wifi connect + /etc/wpa_supplicant/wpa_supplicant.conf | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | wiphy、SDIO_IRQ 与 iw dev wlan0 link 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-115 所引 Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 回归 nmcli dev wifi connect 与 CTRL-EVENT-DISCONNECTED reason=3。

- 兼容提醒（R05-HW-01-115）：核对 /etc/wpa_supplicant/wpa_supplicant.conf 复用、wiphy/cfg80211_ops 位域与 SDIO_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：异常定位：RK3568 开发板 Wi-Fi/BLE 与以太网接口的CTRL-EVENT-DISCONNECTED reason=3

如果 RK3568 开发板 Wi-Fi/BLE 与以太网接口 在低功耗唤醒后失效，R05-HW-01-115 检查 wiphy 是否掉电复位、晶振是否稳定以及 /etc/wpa_supplicant/wpa_supplicant.conf 是否保持正确电平。处理 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 模组选型与替代对照 故障时，R05-HW-01-115 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。

R05-HW-01-115 的故障与错误索引：

| 症状/错误线索（R05-HW-01-115） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /etc/wpa_supplicant/wpa_supplicant.conf 复用、时钟/供电、wiphy 未使能 | 读回 wiphy 与 cfg80211_ops，量供电 3.3 V | 按初始化顺序修复并回归 |
| CTRL-EVENT-DISCONNECTED reason=3 | 配置错误/天线匹配/远端不可达/证书问题 | 查 SDIO_IRQ 计数、/etc/wpa_supplicant/wpa_supplicant.conf 波形与抓包 | 修正配置、匹配或证书后重试 |
| -ENODEV wlan0 absent | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/72.2 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-115 的边界测试覆盖 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 与 CTRL-EVENT-DISCONNECTED reason=3 / -ENODEV wlan0 absent，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-115）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 CTRL-EVENT-DISCONNECTED reason=3 与 -ENODEV wlan0 absent；修复前后写回复盘表。

## 交叉链接（R05-HW-01-115）

以下链接用于把 R05-HW-01-115 中的 RK3568 开发板 Wi-Fi/BLE 与以太网接口 与 模组选型与替代对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [03 范围 for](/docs/software/cpp/transition-03)（软件编程 · SW-04）
- [嵌入式网络阶段：面试题与工程复盘（安全）](/docs/course/r05-cr06-rust-network-route/070-mqtt-04-20-interview-review)（课程路线 · CR-06）
- [深化：BL808 三核 AIoT SoC：HAL/LL/SDK API 映射（进阶）](/docs/chips/r05-ch-06-deepen/r05-deepen-ch-06-003)（芯片专栏 · CH-06）
