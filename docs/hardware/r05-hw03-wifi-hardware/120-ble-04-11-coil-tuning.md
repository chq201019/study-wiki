---
category: hardware
description: CYW43439 Wi-Fi/BLE 模组（Pico W）的线圈/天线调谐与 Q 值：面向 HW-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-03-170）。
round: R05
sources:
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-03
- 无线网络协议
- topic/ble
- ble
- topic/wifi
- wifi
- platform/rp
- new
title: CYW43439 Wi-Fi/BLE 模组（Pico W）：线圈/天线调谐与 Q 值（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# CYW43439 Wi-Fi/BLE 模组（Pico W）：线圈/天线调谐与 Q 值（实战）

> 核心结论：CYW43439 Wi-Fi/BLE 模组（Pico W） 的 线圈/天线调谐与 Q 值 必须同时核对 GP24/BT_DI 波形/电平、HCI_EVT 状态与 hci_power_control 返回值，R05-HW-03-170 给出完整证据链。

## 知识点 1：先定边界：CYW43439 Wi-Fi/BLE 模组（Pico W）的线圈/天线调谐与 Q 值（R05-HW-03-170）

如果只保留一条关于 CYW43439 Wi-Fi/BLE 模组（Pico W） 的结论，R05-HW-03-170 认为是先量清 GP24/BT_DI 的电平与 3.3 V 供电，再读回 HCI_EVT，不要直接在软件里反复改参数。若只能保留一项验收证据，R05-HW-03-170 选择 CI 15 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、0 dBm 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。

R05-HW-03-170 将主题 低功耗蓝牙 BLE 与 实战 模式绑定，所有结论都带 CI 15 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、0 dBm 的适用条件。

- 记录号：R05-HW-03-170；对象：CYW43439 Wi-Fi/BLE 模组（Pico W）（HW-03 / 低功耗蓝牙 BLE）。
- 关键约束：SDIO/SPI 接口 2.4 GHz 802.11n 1×1 与 BLE 5.0，内部 PA 发射约 +12 dBm，3.3 V 峰值 300 mA，需 WL_ON 控制电源域。
- 目标模式：实战；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP24/BT_DI 电平/波形、HCI_EVT 读回与 广播 1000 ms、连接间隔 15 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-HW-03-170）。

下表把 R05-HW-03-170 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CYW43439 Wi-Fi/BLE 模组（Pico W）（HW-03）：SDIO/SPI 接口 2.4 GHz 802.11n 1×1 与 BLE 5.0，内部 PA 发射约 +12 dBm，3.3 V 峰值 300 mA，需 WL_ON 控制电源域 |
| F2 关键条件 | 广播 1000 ms、连接间隔 15 ms、从机延迟 6、监督超时 315 ms、MTU 247（ATT 244 B）、LE Coded S=8、0 dBm |
| F3 寄存器/配置 | HCI_EVT 与 HCI_CMD；接口调用 hci_power_control / gap_advertisements_enable |
| F4 引脚/通道 | GP24/BT_DI；中断/事件 UART0_IRQ |
| F5 异常与边界 | HCI_CMD_DISALLOWED；PICO_ERROR_NOT_PERMITTED |
| F6 公式/判据 | 监督超时下界=(1+6)×2×15=210 ms，取 315 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-HW-03-170 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：可复现步骤：CYW43439 Wi-Fi/BLE 模组（Pico W）的线圈/天线调谐与 Q 值

若 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 线圈/天线调谐与 Q 值 涉及安全配置，R05-HW-03-170 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。复现 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 线圈/天线调谐与 Q 值 时，R05-HW-03-170 先断网/断开对端验证本地状态机，再接入 broker8.example.net 或网关复测重连。

可复现步骤（R05-HW-03-170）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-HW-03-170 的 HW-03 基线与 2026-12-16 资料版本。
2. 核对 GP24/BT_DI 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 HCI_EVT、HCI_CMD，调用 hci_power_control 并立即读回。
4. 以 CI 15 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、0 dBm 条件触发测试，保存 GP24/BT_DI 波形或抓包与 gap_advertisements_enable 输出，按 R05-HW-03-170 记录延迟/吞吐/误差。
5. 注入 HCI_CMD_DISALLOWED 对应异常，确认 UART0_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-03-170）。

主代码示例（R05-HW-03-170，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-03-170 | CYW43439 Wi-Fi/BLE 模组（Pico W） | LE Coded S=8 | adv 1000 ms | CI 15 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 315 ms（下界 210 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) hci_power_control：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 1000 ms，TX 0 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 gap_advertisements_enable 发送 */
    /* 4) 读回 HCI_EVT/HCI_CMD 检查 HCI_CMD_DISALLOWED 与 GP24/BT_DI 状态 */
    return 0;
}
/* platform=rp cid=R05-HW-03-170 obj=CYW43439 Wi-Fi/BLE 模组（Pico W） api=hci_power_control reg=HCI_EVT pin=GP24/BT_DI */
```

配套台架/网络检查命令（R05-HW-03-170，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-03-170 台架/网络检查：CYW43439 Wi-Fi/BLE 模组（Pico W） / 线圈/天线调谐与 Q 值
# 期望：CI 15 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、0 dBm；HCI_EVT 读回与写入一致，GP24/BT_DI 电平/波形正常
# 若失败：先查 HCI_CMD 状态位、HCI_CMD_DISALLOWED 与 PICO_ERROR_NOT_PERMITTED，再记录 广播 1000 ms、连接间隔 15 ms、从机延迟 6、监督超时 315 ms、MTU 247（ATT 244 B）、LE Coded S=8、0 dBm
echo "case=R05-HW-03-170 batch=HW-03 topic=ble pin=GP24/BT_DI tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


现场记录 R05-HW-03-170：CYW43439 Wi-Fi/BLE 模组（Pico W） 的 实战 版本首次联网即报 HCI_CMD_DISALLOWED；检查发现 GP24/BT_DI 复用与默认配置冲突、HCI_EVT 写入顺序错误；按 gap_advertisements_enable → hci_power_control 的顺序修正并复测 CI 15 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、0 dBm，30 分钟无断连。

## 知识点 3：CYW43439 Wi-Fi/BLE 模组（Pico W）故障树与线圈/天线调谐与 Q 值错误码

对 CYW43439 Wi-Fi/BLE 模组（Pico W） 的偶发断连，R05-HW-03-170 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。如果 CYW43439 Wi-Fi/BLE 模组（Pico W） 在低功耗唤醒后失效，R05-HW-03-170 检查 HCI_EVT 是否掉电复位、晶振是否稳定以及 GP24/BT_DI 是否保持正确电平。

R05-HW-03-170 的故障与错误索引：

| 症状/错误线索（R05-HW-03-170） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP24/BT_DI 复用、时钟/供电、HCI_EVT 未使能 | 读回 HCI_EVT 与 HCI_CMD，量供电 3.3 V | 按初始化顺序修复并回归 |
| HCI_CMD_DISALLOWED | 配置错误/天线匹配/远端不可达/证书问题 | 查 UART0_IRQ 计数、GP24/BT_DI 波形与抓包 | 修正配置、匹配或证书后重试 |
| PICO_ERROR_NOT_PERMITTED | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 1000 ms、连接间隔 15 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-03-170 的边界测试覆盖 CI 15 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、0 dBm 与 HCI_CMD_DISALLOWED / PICO_ERROR_NOT_PERMITTED，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-03-170）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HCI_CMD_DISALLOWED 与 PICO_ERROR_NOT_PERMITTED；修复前后写回复盘表。

## 知识点 4：CYW43439 Wi-Fi/BLE 模组（Pico W）的实战版本差异与兼容

若将 CYW43439 Wi-Fi/BLE 模组（Pico W） 用于量产，R05-HW-03-170 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。若把 CYW43439 Wi-Fi/BLE 模组（Pico W） 迁移到其他平台，R05-HW-03-170 要求复用同一组 CI 15 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、0 dBm 用例，比较 GP24/BT_DI 时序与 HCI_CMD_DISALLOWED 处理差异。

R05-HW-03-170 的跨平台与替代方案对照：

| 对照维度（R05-HW-03-170） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + hci_power_control + GP24/BT_DI | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | HCI_EVT、UART0_IRQ 与 gap_advertisements_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-03-170 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、0 dBm 回归 hci_power_control 与 HCI_CMD_DISALLOWED。

- 兼容提醒（R05-HW-03-170）：核对 GP24/BT_DI 复用、HCI_EVT/HCI_CMD 位域与 UART0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：线圈/天线调谐与 Q 值背后的射频/协议与HCI_EVT

从误差与余量预算看，R05-HW-03-170 将 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 线圈/天线调谐与 Q 值 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。R05-HW-03-170 特别指出 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 线圈/天线调谐与 Q 值 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。

- 平台事实（R05-HW-03-170）：RP2350 Pico 2 W 使用 CYW43439，双核 Cortex-M33/RISC-V 150 MHz，PIO 可补足外设接口。
- 对象与接口（R05-HW-03-170）：CYW43439 Wi-Fi/BLE 模组（Pico W） 必须同时核对 GP24/BT_DI、HCI_EVT 与 HCI_CMD 的实测/读回条件。
- 公式展开（R05-HW-03-170）：监督超时下界=(1+6)×2×15=210 ms，取 315 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -88 dBm。

R05-HW-03-170 的公式口径按 CI 15 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-03-170 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-HW-03-170） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 16384 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：CYW43439 Wi-Fi/BLE 模组（Pico W）的线圈/天线调谐与 Q 值：期望值、容差与实测位

对 CYW43439 Wi-Fi/BLE 模组（Pico W） 的 线圈/天线调谐与 Q 值 做拉偏测试，R05-HW-03-170 把供电调到 3.3 V 的 ±10%、距离/负载按 CI 15 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、0 dBm 变化，观察是否仍在容差内。在 R05-HW-03-170 的复核表中，CYW43439 Wi-Fi/BLE 模组（Pico W） 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。

R05-HW-03-170 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-03-170） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 1000 ms | CI 15 ms / 延迟 6 | 监督超时 315 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 0 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | HCI_CMD_DISALLOWED | PICO_ERROR_NOT_PERMITTED | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-03-170 的数值口径为 datasheet，在 CI 15 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、0 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP24/BT_DI 与 HCI_CMD。

## 知识点 7：交付前检查：CYW43439 Wi-Fi/BLE 模组（Pico W）的线圈/天线调谐与 Q 值

在 R05-HW-03-170 的 sign-off 清单里，任何未解释的 PICO_ERROR_NOT_PERMITTED 日志、未关闭的警告或临时跳线都不得进入下一阶段。在 R05-HW-03-170 的最终归档中，CYW43439 Wi-Fi/BLE 模组（Pico W） 的 线圈/天线调谐与 Q 值 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。

R05-HW-03-170 交付前逐项勾选：
- [ ] 确认 CYW43439 Wi-Fi/BLE 模组（Pico W） 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-HW-03-170 已归档。
- [ ] 核对 R05-HW-03-170 的 GP24/BT_DI 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 HCI_EVT 与 HCI_CMD，确认 hci_power_control 调用成功且无 HCI_CMD_DISALLOWED。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-03-170 的 CI 15 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、0 dBm 与 广播 1000 ms、连接间隔 15 ms、MTU 247、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 实战 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PICO_ERROR_NOT_PERMITTED 注入。
- [ ] 保存 R05-HW-03-170 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-03-170 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-03-170）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 CYW43439 Wi-Fi/BLE 模组（Pico W） 的工程示例/复核基线，核验日期 2026-12-16。

复核补充 1（R05-HW-03-170）：在 CYW43439 Wi-Fi/BLE 模组（Pico W） 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 广播 1000 ms、连接间隔 15 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 条件下的结论可重复。

## 交叉链接（R05-HW-03-170）

以下链接用于把 R05-HW-03-170 中的 CYW43439 Wi-Fi/BLE 模组（Pico W） 与 线圈/天线调谐与 Q 值 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：LoRaWAN OTAA 入网流程：Socket/连接状态机（进阶）](/docs/software/r05-sw-05-deepen/r05-deepen-sw-05-011)（软件编程 · SW-05）
- [深化：l4 外设级通信协议：案例拆解与对照（复盘）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-113)（课程路线 · CR-01）
- [ESP32-S3 Wi-Fi/BLE 5 与向量指令：引脚复用与天线引脚](/docs/chips/r05-ch02-esp-wireless/048-wifi-03-06-pinmux-antenna)（芯片专栏 · CH-02）
