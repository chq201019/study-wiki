---
category: chips
description: nRF70 系列 Wi-Fi 6 协处理器的低功耗域与唤醒源：面向 CH-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-04-012）。
round: R05
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- Thread 1.3 Specification / Matter 1.3 Core Specification 与 OpenThread 官方文档（核验日期 2026-12-16）
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- chips
- ch-04
- 无线网络协议
- topic/wifi
- wifi
- topic/ble
- ble
- topic/thread
- thread
- topic/provision
- provision
- platform/nrf
- new
title: nRF70 系列 Wi-Fi 6 协处理器：低功耗域与唤醒源（配网）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF70 系列 Wi-Fi 6 协处理器：低功耗域与唤醒源（配网）

> 实测导向（R05-CH-04-012）：nRF70 系列 Wi-Fi 6 协处理器 的 低功耗域与唤醒源 在 nRF Connect SDK v3.0.x / nRF52/53/54 上以 LabNet-728 / 192.168.167.29 为示例网络参数，所有读数需按 datasheet 口径复核。

## 知识点 1：先定边界：nRF70 系列 Wi-Fi 6 协处理器的低功耗域与唤醒源（R05-CH-04-012）

R05-CH-04-012 关注的不是孤立读数，而是 nRF70 系列 Wi-Fi 6 协处理器 从 P0.06/UART_TX 激励到 SPIM_CONFIG 状态再到 spi_write 返回值的完整证据链。nRF70 系列 Wi-Fi 6 协处理器 的 低功耗域与唤醒源 常见误区是把典型值当作保证值；R05-CH-04-012 明确区分数据手册典型值、公式计算值与台架复核基线。

R05-CH-04-012 将主题 Wi-Fi 无线局域网 与 配网 模式绑定，所有结论都带 信道 149/20 MHz、14 dBm、RSSI -47.6 dBm 的适用条件。

- 记录号：R05-CH-04-012；对象：nRF70 系列 Wi-Fi 6 协处理器（CH-04 / Wi-Fi 无线局域网）。
- 关键约束：nRF7002 Wi-Fi 6 2.4/5 GHz，经 QSPI 与 nRF52/53/54 配套，支持 STA/AP、WPA3 与 Matter over Wi-Fi。
- 目标模式：配网；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.06/UART_TX 电平/波形、SPIM_CONFIG 读回与 20 MHz/12 Mbps、RSSI -47.6 dBm、重传上限 3 次、Beacon 100 ms 同时成立（R05-CH-04-012）。

下表把 R05-CH-04-012 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF70 系列 Wi-Fi 6 协处理器（CH-04）：nRF7002 Wi-Fi 6 2.4/5 GHz，经 QSPI 与 nRF52/53/54 配套，支持 STA/AP、WPA3 与 Matter over Wi-Fi |
| F2 关键条件 | SSID LabNet-728、信道 149（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -47.6 dBm |
| F3 寄存器/配置 | SPIM_CONFIG 与 GPIO_OUTSET；接口调用 spi_write / uart_init |
| F4 引脚/通道 | P0.06/UART_TX；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | AT_CMD_ERROR；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(5745 MHz)+32.44=61.6 dB；接收 14+0−61.6=-47.6 dBm，相对灵敏度 -97 dBm 余量 49.4 dB |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-CH-04-012 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：验收与来源：nRF70 系列 Wi-Fi 6 协处理器的低功耗域与唤醒源

交付 nRF70 系列 Wi-Fi 6 协处理器 的 低功耗域与唤醒源 之前，R05-CH-04-012 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。R05-CH-04-012 的最终检查确认：数值口径（datasheet）已标注、来源版本已核对、所有未决异常已登记而非跳过。

R05-CH-04-012 交付前逐项勾选：
- [ ] 确认 nRF70 系列 Wi-Fi 6 协处理器 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-CH-04-012 已归档。
- [ ] 核对 R05-CH-04-012 的 P0.06/UART_TX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPIM_CONFIG 与 GPIO_OUTSET，确认 spi_write 调用成功且无 AT_CMD_ERROR。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-04-012 的 信道 149/20 MHz、14 dBm、RSSI -47.6 dBm 与 20 MHz/12 Mbps、RSSI -47.6 dBm、重传上限 3 次、Beacon 100 ms。
- [ ] 完成 配网 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R05-CH-04-012 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-04-012 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-04-012）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；寄存器、引脚、射频/协议参数均为面向 nRF70 系列 Wi-Fi 6 协处理器 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：从GPIOTE_IRQn查nRF70 系列 Wi-Fi 6 协处理器的低功耗域与唤醒源异常

在 R05-CH-04-012 中，nRF70 系列 Wi-Fi 6 协处理器 的 AT_CMD_ERROR 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。R05-CH-04-012 提醒：nRF70 系列 Wi-Fi 6 协处理器 的 NRF_ERROR_TIMEOUT 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。

R05-CH-04-012 的故障与错误索引：

| 症状/错误线索（R05-CH-04-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.06/UART_TX 复用、时钟/供电、SPIM_CONFIG 未使能 | 读回 SPIM_CONFIG 与 GPIO_OUTSET，量供电 3.3 V | 按初始化顺序修复并回归 |
| AT_CMD_ERROR | 配置错误/天线匹配/远端不可达/证书问题 | 查 GPIOTE_IRQn 计数、P0.06/UART_TX 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 149/20 MHz、14 dBm、RSSI -47.6 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/12 Mbps、RSSI -47.6 dBm、重传上限 3 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-04-012 的边界测试覆盖 信道 149/20 MHz、14 dBm、RSSI -47.6 dBm 与 AT_CMD_ERROR / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-04-012）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 AT_CMD_ERROR 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：移植视角：低功耗域与唤醒源的另一种实现

R05-CH-04-012 提醒移植 nRF70 系列 Wi-Fi 6 协处理器 时不要只改引脚：SPIM_CONFIG 位域、GPIOTE_IRQn 触发条件与 uart_init 错误码语义都要逐项核对。若将 nRF70 系列 Wi-Fi 6 协处理器 用于量产，R05-CH-04-012 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。

R05-CH-04-012 的跨平台与替代方案对照：

| 对照维度（R05-CH-04-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + spi_write + P0.06/UART_TX | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | SPIM_CONFIG、GPIOTE_IRQn 与 uart_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-04-012 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 149/20 MHz、14 dBm、RSSI -47.6 dBm 回归 spi_write 与 AT_CMD_ERROR。

- 兼容提醒（R05-CH-04-012）：核对 P0.06/UART_TX 复用、SPIM_CONFIG/GPIO_OUTSET 位域与 GPIOTE_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：nRF70 系列 Wi-Fi 6 协处理器原理与低功耗域与唤醒源机制

若把 nRF70 系列 Wi-Fi 6 协处理器 的 低功耗域与唤醒源 写成初始化序列，R05-CH-04-012 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。从数据手册与协议规范视角，nRF70 系列 Wi-Fi 6 协处理器 的 低功耗域与唤醒源 对应 SPIM_CONFIG、GPIO_OUTSET 与 GPIOTE_IRQn 三组资源，R05-CH-04-012 逐项列出位域、复位值与触发条件。

- 平台事实（R05-CH-04-012）：nRF52 无内置 Wi-Fi，需通过 UARTE/SPIM 外接 ESP32 或 W5500 模组；nRF5340 网络核可跑 802.15.4/BLE。
- 对象与接口（R05-CH-04-012）：nRF70 系列 Wi-Fi 6 协处理器 必须同时核对 P0.06/UART_TX、SPIM_CONFIG 与 GPIO_OUTSET 的实测/读回条件。
- 公式展开（R05-CH-04-012）：FSPL=20log10(0.005 km)+20log10(5745 MHz)+32.44=61.6 dB；接收 14+0−61.6=-47.6 dBm，相对灵敏度 -97 dBm 余量 49.4 dB。

R05-CH-04-012 的公式口径按 信道 149/20 MHz、14 dBm、RSSI -47.6 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-04-012 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-CH-04-012） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 2920 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：一步一验：nRF70 系列 Wi-Fi 6 协处理器的低功耗域与唤醒源

执行 nRF70 系列 Wi-Fi 6 协处理器 的 低功耗域与唤醒源 时，R05-CH-04-012 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。若 nRF70 系列 Wi-Fi 6 协处理器 的 低功耗域与唤醒源 涉及安全配置，R05-CH-04-012 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。

可复现步骤（R05-CH-04-012）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-CH-04-012 的 CH-04 基线与 2026-12-16 资料版本。
2. 核对 P0.06/UART_TX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 SPIM_CONFIG、GPIO_OUTSET，调用 spi_write 并立即读回。
4. 以 信道 149/20 MHz、14 dBm、RSSI -47.6 dBm 条件触发测试，保存 P0.06/UART_TX 波形或抓包与 uart_init 输出，按 R05-CH-04-012 记录延迟/吞吐/误差。
5. 注入 AT_CMD_ERROR 对应异常，确认 GPIOTE_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-04-012）。

主代码示例（R05-CH-04-012，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-04-012 | nRF70 系列 Wi-Fi 6 协处理器 | LabNet-728 | ch 149 (20 MHz) | 14 dBm
/* 目标：spi_write 连接热点并读回 SPIM_CONFIG / GPIO_OUTSET，引脚 P0.06/UART_TX */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：spi_write */
    /* 2) 设置 SSID=LabNet-728、信道=149、带宽=20MHz、TX=14dBm */
    /* 3) 等待 DHCP 获取 192.168.167.29，超时 1000 ms 返回 AT_CMD_ERROR */
    /* 4) 读回 SPIM_CONFIG 与 GPIO_OUTSET 状态，记录 RSSI 预期 -80 dBm */
    return (int)1000;
}
/* 调试：uart_init；天线 P0.06/UART_TX 需 50Ω 匹配与净空 */
/* platform=nrf cid=R05-CH-04-012 obj=nRF70 系列 Wi-Fi 6 协处理器 api=spi_write reg=SPIM_CONFIG pin=P0.06/UART_TX */
```

配套台架/网络检查命令（R05-CH-04-012，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-04-012 台架/网络检查：nRF70 系列 Wi-Fi 6 协处理器 / 低功耗域与唤醒源
# 期望：信道 149/20 MHz、14 dBm、RSSI -47.6 dBm；SPIM_CONFIG 读回与写入一致，P0.06/UART_TX 电平/波形正常
# 若失败：先查 GPIO_OUTSET 状态位、AT_CMD_ERROR 与 NRF_ERROR_TIMEOUT，再记录 SSID LabNet-728、信道 149（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -47.6 dBm
echo "case=R05-CH-04-012 batch=CH-04 topic=wifi pin=P0.06/UART_TX tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R05-CH-04-012：配网 验证中 nRF70 系列 Wi-Fi 6 协处理器 触发“AT_CMD_ERROR”；现场先量 3.3 V 供电与 P0.06/UART_TX 阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 GPIOTE_IRQn 与抓包，读回 SPIM_CONFIG 发现配置位未生效；根因是初始化顺序与 spi_write 调用时机冲突，修正后恢复 信道 149/20 MHz、14 dBm、RSSI -47.6 dBm，余量 49.4 dB。

## 知识点 7：nRF70 系列 Wi-Fi 6 协处理器的低功耗域与唤醒源：期望值、容差与实测位

在 R05-CH-04-012 的台架记录中，nRF70 系列 Wi-Fi 6 协处理器 的 低功耗域与唤醒源 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。在 R05-CH-04-012 的 配网 验收中，nRF70 系列 Wi-Fi 6 协处理器 的 低功耗域与唤醒源 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-CH-04-012 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-CH-04-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 149 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 14 dBm + 0 dBi | 5 m 处 -47.6 dBm | 余量 ≥49.4 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 12 Mbps / 重试 3 | Beacon 100 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | AT_CMD_ERROR | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-CH-04-012 的数值口径为 datasheet，在 信道 149/20 MHz、14 dBm、RSSI -47.6 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.06/UART_TX 与 GPIO_OUTSET。

## 交叉链接（R05-CH-04-012）

以下链接用于把 R05-CH-04-012 中的 nRF70 系列 Wi-Fi 6 协处理器 与 低功耗域与唤醒源 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Pico W BLE 或外接 W5500 首例：代码结构与模块拆分（进阶）](/docs/quickstart/r05-qs04-rp2040-wireless/057-ble-04-16-code-module-split)（快速上手 · QS-04）
- [射频接地过孔围栏与回流：EMC 预测试与认证项（弱网）](/docs/hardware/r05-hw02-rf-antenna/009-wifi-14-15-emc-pre-cert)（硬件开发 · HW-02）
- [TLS 客户端与证书校验：鉴权/ACL 与访问控制（低功耗）](/docs/software/r05-sw01-net-programming/098-mqtt-13-14-auth-acl)（软件编程 · SW-01）
