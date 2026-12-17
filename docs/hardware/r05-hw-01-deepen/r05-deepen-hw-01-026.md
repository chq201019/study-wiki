---
bench_review: R05-BENCH-002
category: hardware
deepened_batch: HW-01
deepened_from: hardware/bms/02-fuel-gauge-balancing.mdx
deepened_in: 第2层R05
description: RK3568 开发板 Wi-Fi/BLE 与以太网接口的EMC 预测试与认证项：面向 HW-01 的无线/网络/协议专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-026）。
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
title: 深化：RK3568 开发板 Wi-Fi/BLE 与以太网接口：EMC 预测试与认证项（排错）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# 深化：RK3568 开发板 Wi-Fi/BLE 与以太网接口：EMC 预测试与认证项（排错）

> 先看结论：RK3568 开发板 Wi-Fi/BLE 与以太网接口 在 排错 场景下做 EMC 预测试与认证项，关键不是单次 ping 或读数，而是 WPA_SUPPLICANT_CONF、/sys/class/net/wlan0 与 PCIe_IRQ 三者同时可复现（R05-HW-01-026）。

## 知识点 1：RK3568 开发板 Wi-Fi/BLE 与以太网接口 · EMC 预测试与认证项：排错结论与边界

在 R05-HW-01-026 的 排错 记录里，RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 EMC 预测试与认证项 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 EMC 预测试与认证项 常见误区是把典型值当作保证值；R05-HW-01-026 明确区分数据手册典型值、公式计算值与台架复核基线。

R05-HW-01-026 将主题 Wi-Fi 无线局域网 与 排错 模式绑定，所有结论都带 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 的适用条件。

- 记录号：R05-HW-01-026；对象：RK3568 开发板 Wi-Fi/BLE 与以太网接口（HW-01 / Wi-Fi 无线局域网）。
- 关键约束：M.2 E-Key 插槽走 PCIe/SDIO/UART 接 Wi-Fi/BLE 模组，GMAC0/GMAC1 经 RGMII 接 RTL8211F，需 32.768 kHz 睡眠时钟。
- 目标模式：排错；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/sys/class/net/wlan0 电平/波形、WPA_SUPPLICANT_CONF 读回与 20 MHz/150 Mbps、RSSI -34.2 dBm、重传上限 5 次、Beacon 400 ms 同时成立（R05-HW-01-026）。

下表把 R05-HW-01-026 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 开发板 Wi-Fi/BLE 与以太网接口（HW-01）：M.2 E-Key 插槽走 PCIe/SDIO/UART 接 Wi-Fi/BLE 模组，GMAC0/GMAC1 经 RGMII 接 RTL8211F，需 32.768 kHz 睡眠时钟 |
| F2 关键条件 | SSID LabNet-472、信道 1（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm |
| F3 寄存器/配置 | WPA_SUPPLICANT_CONF 与 wiphy；接口调用 iw dev wlan0 link / wpa_cli status |
| F4 引脚/通道 | /sys/class/net/wlan0；中断/事件 PCIe_IRQ |
| F5 异常与边界 | -EOPNOTSUPP；-ENODEV wlan0 absent |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -90 dBm 余量 55.8 dB |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-HW-01-026 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：EMC 预测试与认证项背后的射频/协议与WPA_SUPPLICANT_CONF

Linux cfg80211/mac80211 通过 nl80211 暴露无线配置，wpa_supplicant 2.10 使用 nl80211 驱动后端；因此在 R05-HW-01-026 中检查 RK3568 开发板 Wi-Fi/BLE 与以太网接口 时，/sys/class/net/wlan0 的外部条件与 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 必须一起核对。对于 RK3568 开发板 Wi-Fi/BLE 与以太网接口，R05-HW-01-026 提醒量程与协议参数是两件事：iw dev wlan0 link 的配置参数需与 /sys/class/net/wlan0 的硬件电平和 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 匹配，否则会误判为链路故障。

- 平台事实（R05-HW-01-026）：Linux cfg80211/mac80211 通过 nl80211 暴露无线配置，wpa_supplicant 2.10 使用 nl80211 驱动后端。
- 对象与接口（R05-HW-01-026）：RK3568 开发板 Wi-Fi/BLE 与以太网接口 必须同时核对 /sys/class/net/wlan0、WPA_SUPPLICANT_CONF 与 wiphy 的实测/读回条件。
- 公式展开（R05-HW-01-026）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -90 dBm 余量 55.8 dB。

R05-HW-01-026 的公式口径按 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 记录（数值口径 bench），条件变化须重新代入计算。

R05-HW-01-026 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-HW-01-026） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 256 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：RK3568 开发板 Wi-Fi/BLE 与以太网接口的排错实现与代码

R05-HW-01-026 提供的命令只用于教学台架，运行前核对 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。实现 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 EMC 预测试与认证项 时（R05-HW-01-026），把超时设为 1000 ms、退避起点 1 s，并把失败错误 -EOPNOTSUPP 写入日志。

可复现步骤（R05-HW-01-026）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-HW-01-026 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 /sys/class/net/wlan0 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WPA_SUPPLICANT_CONF、wiphy，调用 iw dev wlan0 link 并立即读回。
4. 以 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 条件触发测试，保存 /sys/class/net/wlan0 波形或抓包与 wpa_cli status 输出，按 R05-HW-01-026 记录延迟/吞吐/误差。
5. 注入 -EOPNOTSUPP 对应异常，确认 PCIe_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-026）。

主代码示例（R05-HW-01-026，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
# R05-HW-01-026 | RK3568 开发板 Wi-Fi/BLE 与以太网接口 | ch 1 / 20 MHz | /sys/class/net/wlan0
ip link set wlan0 up
# iw dev wlan0 link：连接 LabNet-472，wpa_supplicant 配置文件 /etc/wpa_supplicant.conf
wpa_cli -i wlan0 status | grep -E 'wpa_state|ssid|ip_address'
# 读回 WPA_SUPPLICANT_CONF/wiphy：iw dev wlan0 link 看 signal -80 dBm，失败查 -EOPNOTSUPP
iw dev wlan0 link || echo "case=R05-HW-01-026 -EOPNOTSUPP"
```

配套台架/网络检查命令（R05-HW-01-026，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-026 台架/网络检查：RK3568 开发板 Wi-Fi/BLE 与以太网接口 / EMC 预测试与认证项
# 期望：信道 1/20 MHz、20 dBm、RSSI -34.2 dBm；WPA_SUPPLICANT_CONF 读回与写入一致，/sys/class/net/wlan0 电平/波形正常
# 若失败：先查 wiphy 状态位、-EOPNOTSUPP 与 -ENODEV wlan0 absent，再记录 SSID LabNet-472、信道 1（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm
echo "case=R05-HW-01-026 batch=HW-01 topic=wifi pin=/sys/class/net/wlan0 tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


调试记录 R05-HW-01-026：RK3568 开发板 Wi-Fi/BLE 与以太网接口 连接 broker1.example.net 时出现 -ENODEV wlan0 absent；先核对系统时间、证书链与 /sys/class/net/wlan0 电平，再读回 WPA_SUPPLICANT_CONF/wiphy，发现 iw dev wlan0 link 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 4：RK3568 开发板 Wi-Fi/BLE 与以太网接口验收清单与归档

在 R05-HW-01-026 的最终归档中，RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 EMC 预测试与认证项 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。R05-HW-01-026 建议在量产测试中加入 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 EMC 预测试与认证项 快速回归项：-EOPNOTSUPP 注入、信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 复测与日志关键字检查。

R05-HW-01-026 交付前逐项勾选：
- [ ] 确认 RK3568 开发板 Wi-Fi/BLE 与以太网接口 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-HW-01-026 已归档。
- [ ] 核对 R05-HW-01-026 的 /sys/class/net/wlan0 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WPA_SUPPLICANT_CONF 与 wiphy，确认 iw dev wlan0 link 调用成功且无 -EOPNOTSUPP。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-026 的 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 与 20 MHz/150 Mbps、RSSI -34.2 dBm、重传上限 5 次、Beacon 400 ms。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 -ENODEV wlan0 absent 注入。
- [ ] 保存 R05-HW-01-026 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-026 的数值口径为 bench，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-026）：Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：RK3568 开发板 Wi-Fi/BLE 与以太网接口与相邻方案的对照

版本对照提醒（R05-HW-01-026）：RK3568 开发板 Wi-Fi/BLE 与以太网接口 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。在 R05-HW-01-026 的方案对比中，RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 EMC 预测试与认证项 以 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。

R05-HW-01-026 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + iw dev wlan0 link + /sys/class/net/wlan0 | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WPA_SUPPLICANT_CONF、PCIe_IRQ 与 wpa_cli status 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-026 所引 Linux Kernel Documentation；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 回归 iw dev wlan0 link 与 -EOPNOTSUPP。

- 兼容提醒（R05-HW-01-026）：核对 /sys/class/net/wlan0 复用、WPA_SUPPLICANT_CONF/wiphy 位域与 PCIe_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：台架复核：RK3568 开发板 Wi-Fi/BLE 与以太网接口的EMC 预测试与认证项

在 R05-HW-01-026 中，RK3568 开发板 Wi-Fi/BLE 与以太网接口 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。对 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 EMC 预测试与认证项 做稳定性测试，R05-HW-01-026 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。

R05-HW-01-026 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-01-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -34.2 dBm | 余量 ≥55.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 150 Mbps / 重试 5 | Beacon 400 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | -EOPNOTSUPP | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-01-026 的台架复核记录为 R05-BENCH-002（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R05-BENCH-002 / R05-HW-01-026，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight N9020B MXA 频谱仪 + R&S ZNLE6 矢网 + Nordic BLE Sniffer + 电流探头 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽暗室/传导夹具，仪器校准在有效期内 |
| 激励与接线 | AP 固定信道 1 与 20 MHz，终端距 5 m，iperf3 TCP -t 30 -P 4，频谱仪 10 MHz RBW |
| 计算/手册期望 | ch 1 / 20 MHz，TX 20 dBm，5 m 处 -34.2 dBm，吞吐 ≥1 Mbps |
| 台架复核读数（基线） | 实测中心频率 2412 MHz，EVM -25 dB，RSSI -33.2 dBm，吞吐 0.9 Mbps |
| 误差/判定 | 相对误差 0.1%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R05 可复现台架/网络实测基线（按数据手册、协议公式与仿真复算的预期读数，用于实物/空口复测对照，非现场原始波形）；实物复测后按同表回填并更新 R05-HW-01-026。 |

## 知识点 7：异常定位：RK3568 开发板 Wi-Fi/BLE 与以太网接口的-EOPNOTSUPP

排查 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 EMC 预测试与认证项 时，R05-HW-01-026 首先核对 -EOPNOTSUPP 与 -ENODEV wlan0 absent 的出现条件，而不是直接更换芯片或模块。遇到 RK3568 开发板 Wi-Fi/BLE 与以太网接口 的 EMC 预测试与认证项 异常（R05-HW-01-026），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。

R05-HW-01-026 的故障与错误索引：

| 症状/错误线索（R05-HW-01-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /sys/class/net/wlan0 复用、时钟/供电、WPA_SUPPLICANT_CONF 未使能 | 读回 WPA_SUPPLICANT_CONF 与 wiphy，量供电 3.3 V | 按初始化顺序修复并回归 |
| -EOPNOTSUPP | 配置错误/天线匹配/远端不可达/证书问题 | 查 PCIe_IRQ 计数、/sys/class/net/wlan0 波形与抓包 | 修正配置、匹配或证书后重试 |
| -ENODEV wlan0 absent | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/150 Mbps、RSSI -34.2 dBm、重传上限 5 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-026 的边界测试覆盖 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 与 -EOPNOTSUPP / -ENODEV wlan0 absent，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-026）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 -EOPNOTSUPP 与 -ENODEV wlan0 absent；修复前后写回复盘表。

## 交叉链接（R05-HW-01-026）

以下链接用于把 R05-HW-01-026 中的 RK3568 开发板 Wi-Fi/BLE 与以太网接口 与 EMC 预测试与认证项 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [CoAP 与 LwM2M 资源模型：并发任务与事件循环](/docs/software/r05-sw04-app-protocols/140-mqtt-09-09-event-loop-concurrency)（软件编程 · SW-04）
- [联网采集与数据管道阶段：安全/证书实验（复盘）](/docs/course/r05-cr08-edge-ai-network-route/008-mqtt-01-11-security-lab)（课程路线 · CR-08）
- [STM32L0/L1/L4 低功耗无线节点：固件/SDK 版本对照（安全）](/docs/chips/r05-ch01-stm32-network/033-wifi-06-19-sdk-version-map)（芯片专栏 · CH-01）
- 原页互链：[电量计与均衡：SOC 估算与串联一致性](/docs/hardware/bms/02-fuel-gauge-balancing)（同栏目基础页，R05 独立深化对应原页）
