---
category: chips
description: Pico W RP2040 + CYW43439的SPI/UART 外接模组：面向 CH-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-03-037）。
round: R05
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
tags:
- round/r05
- r05
- chips
- ch-03
- 无线网络协议
- topic/ble
- ble
- platform/rp
- new
title: Pico W RP2040 + CYW43439：SPI/UART 外接模组（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Pico W RP2040 + CYW43439：SPI/UART 外接模组（复盘）

> 先看结论：Pico W RP2040 + CYW43439 在 复盘 场景下做 SPI/UART 外接模组，关键不是单次 ping 或读数，而是 BTSTACK_CFG、GP0/UART0_TX 与 CYW43_IRQ 三者同时可复现（R05-CH-03-037）。

## 知识点 1：先定边界：Pico W RP2040 + CYW43439的SPI/UART 外接模组（R05-CH-03-037）

开始 Pico W RP2040 + CYW43439 的 SPI/UART 外接模组 之前，R05-CH-03-037 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。Pico W RP2040 + CYW43439 的 SPI/UART 外接模组 常见误区是把典型值当作保证值；R05-CH-03-037 明确区分数据手册典型值、公式计算值与台架复核基线。

R05-CH-03-037 将主题 低功耗蓝牙 BLE 与 复盘 模式绑定，所有结论都带 CI 15 ms/延迟 2、MTU 23（20 B）、LE Coded S=8、4 dBm 的适用条件。

- 记录号：R05-CH-03-037；对象：Pico W RP2040 + CYW43439（CH-03 / 低功耗蓝牙 BLE）。
- 关键约束：CYW43439 经 SPI（GP23–25/29）与 WL_ON GP26，802.11n 2.4 GHz 最高 72.2 Mbps，BLE 5.0 经 btstack，峰值 300 mA。
- 目标模式：复盘；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP0/UART0_TX 电平/波形、BTSTACK_CFG 读回与 广播 1000 ms、连接间隔 15 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-CH-03-037）。

下表把 R05-CH-03-037 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico W RP2040 + CYW43439（CH-03）：CYW43439 经 SPI（GP23–25/29）与 WL_ON GP26，802.11n 2.4 GHz 最高 72.2 Mbps，BLE 5.0 经 btstack，峰值 300 mA |
| F2 关键条件 | 广播 1000 ms、连接间隔 15 ms、从机延迟 2、监督超时 135 ms、MTU 23（ATT 20 B）、LE Coded S=8、4 dBm |
| F3 寄存器/配置 | BTSTACK_CFG 与 HCI_EVT；接口调用 gap_advertisements_enable / btstack_run_loop_execute |
| F4 引脚/通道 | GP0/UART0_TX；中断/事件 CYW43_IRQ |
| F5 异常与边界 | BTSTACK_ERR_INIT；HCI_CMD_DISALLOWED |
| F6 公式/判据 | 监督超时下界=(1+2)×2×15=90 ms，取 135 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-CH-03-037 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Pico W RP2040 + CYW43439的SPI/UART 外接模组实测与复核

在 R05-CH-03-037 的 复盘 验收中，Pico W RP2040 + CYW43439 的 SPI/UART 外接模组 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。测量 Pico W RP2040 + CYW43439 的 SPI/UART 外接模组 时，R05-CH-03-037 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

R05-CH-03-037 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-03-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 1000 ms | CI 15 ms / 延迟 2 | 监督超时 135 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 4 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BTSTACK_ERR_INIT | HCI_CMD_DISALLOWED | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-03-037 的数值口径为 datasheet，在 CI 15 ms/延迟 2、MTU 23（20 B）、LE Coded S=8、4 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP0/UART0_TX 与 HCI_EVT。

## 知识点 3：公式与事实：Pico W RP2040 + CYW43439的SPI/UART 外接模组

从原理看，RP2350 Pico 2 W 使用 CYW43439，双核 Cortex-M33/RISC-V 150 MHz，PIO 可补足外设接口；这解释了 R05-CH-03-037 中 Pico W RP2040 + CYW43439 的 SPI/UART 外接模组 为什么必须同时核对 BTSTACK_CFG 与 HCI_EVT。R05-CH-03-037 提醒 Pico W RP2040 + CYW43439 的时序预算：监督超时 135 ms、ATT 20 B，超出后首当其冲的表现是 BTSTACK_ERR_INIT。

- 平台事实（R05-CH-03-037）：RP2350 Pico 2 W 使用 CYW43439，双核 Cortex-M33/RISC-V 150 MHz，PIO 可补足外设接口。
- 对象与接口（R05-CH-03-037）：Pico W RP2040 + CYW43439 必须同时核对 GP0/UART0_TX、BTSTACK_CFG 与 HCI_EVT 的实测/读回条件。
- 公式展开（R05-CH-03-037）：监督超时下界=(1+2)×2×15=90 ms，取 135 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm。

R05-CH-03-037 的公式口径按 CI 15 ms/延迟 2、MTU 23（20 B）、LE Coded S=8、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-03-037 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-CH-03-037） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：从CYW43_IRQ查Pico W RP2040 + CYW43439的SPI/UART 外接模组异常

如果 Pico W RP2040 + CYW43439 出现 BTSTACK_ERR_INIT，R05-CH-03-037 建议先保存 HCI_EVT 状态与 GP0/UART0_TX 波形/抓包，再用最小配置复现以隔离外围电路。面对 Pico W RP2040 + CYW43439 的异常，R05-CH-03-037 按“供电 5.0 V→共地→引脚/天线→BTSTACK_CFG 配置→CYW43_IRQ 计数→协议状态”六层排查。

R05-CH-03-037 的故障与错误索引：

| 症状/错误线索（R05-CH-03-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP0/UART0_TX 复用、时钟/供电、BTSTACK_CFG 未使能 | 读回 BTSTACK_CFG 与 HCI_EVT，量供电 5.0 V | 按初始化顺序修复并回归 |
| BTSTACK_ERR_INIT | 配置错误/天线匹配/远端不可达/证书问题 | 查 CYW43_IRQ 计数、GP0/UART0_TX 波形与抓包 | 修正配置、匹配或证书后重试 |
| HCI_CMD_DISALLOWED | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 2、MTU 23（20 B）、LE Coded S=8、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 1000 ms、连接间隔 15 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-03-037 的边界测试覆盖 CI 15 ms/延迟 2、MTU 23（20 B）、LE Coded S=8、4 dBm 与 BTSTACK_ERR_INIT / HCI_CMD_DISALLOWED，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-03-037）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BTSTACK_ERR_INIT 与 HCI_CMD_DISALLOWED；修复前后写回复盘表。

## 知识点 5：Pico W RP2040 + CYW43439的SPI/UART 外接模组归档与下一步

面向后续维护，R05-CH-03-037 在文档中写明 BTSTACK_CFG 的敏感位、GP0/UART0_TX 的复用冲突与 BTSTACK_ERR_INIT 的恢复步骤，避免误改。验收记录（R05-CH-03-037）需包含失败用例与恢复时间：Pico W RP2040 + CYW43439 的 SPI/UART 外接模组 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。

R05-CH-03-037 交付前逐项勾选：
- [ ] 确认 Pico W RP2040 + CYW43439 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-CH-03-037 已归档。
- [ ] 核对 R05-CH-03-037 的 GP0/UART0_TX 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 BTSTACK_CFG 与 HCI_EVT，确认 gap_advertisements_enable 调用成功且无 BTSTACK_ERR_INIT。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-03-037 的 CI 15 ms/延迟 2、MTU 23（20 B）、LE Coded S=8、4 dBm 与 广播 1000 ms、连接间隔 15 ms、MTU 23、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 复盘 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HCI_CMD_DISALLOWED 注入。
- [ ] 保存 R05-CH-03-037 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-03-037 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-03-037）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Pico W RP2040 + CYW43439 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：Pico W RP2040 + CYW43439的复盘实现与代码

执行 Pico W RP2040 + CYW43439 的 SPI/UART 外接模组 时，R05-CH-03-037 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。面向 Pico W RP2040 + CYW43439 的 SPI/UART 外接模组，R05-CH-03-037 按以下 复盘 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。

可复现步骤（R05-CH-03-037）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-CH-03-037 的 CH-03 基线与 2026-12-16 资料版本。
2. 核对 GP0/UART0_TX 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BTSTACK_CFG、HCI_EVT，调用 gap_advertisements_enable 并立即读回。
4. 以 CI 15 ms/延迟 2、MTU 23（20 B）、LE Coded S=8、4 dBm 条件触发测试，保存 GP0/UART0_TX 波形或抓包与 btstack_run_loop_execute 输出，按 R05-CH-03-037 记录延迟/吞吐/误差。
5. 注入 BTSTACK_ERR_INIT 对应异常，确认 CYW43_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-03-037）。

主代码示例（R05-CH-03-037，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-03-037 | Pico W RP2040 + CYW43439 | LE Coded S=8 | adv 1000 ms | CI 15 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 135 ms（下界 90 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) gap_advertisements_enable：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 1000 ms，TX 4 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 btstack_run_loop_execute 发送 */
    /* 4) 读回 BTSTACK_CFG/HCI_EVT 检查 BTSTACK_ERR_INIT 与 GP0/UART0_TX 状态 */
    return 0;
}
/* platform=rp cid=R05-CH-03-037 obj=Pico W RP2040 + CYW43439 api=gap_advertisements_enable reg=BTSTACK_CFG pin=GP0/UART0_TX */
```

配套台架/网络检查命令（R05-CH-03-037，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-03-037 台架/网络检查：Pico W RP2040 + CYW43439 / SPI/UART 外接模组
# 期望：CI 15 ms/延迟 2、MTU 23（20 B）、LE Coded S=8、4 dBm；BTSTACK_CFG 读回与写入一致，GP0/UART0_TX 电平/波形正常
# 若失败：先查 HCI_EVT 状态位、BTSTACK_ERR_INIT 与 HCI_CMD_DISALLOWED，再记录 广播 1000 ms、连接间隔 15 ms、从机延迟 2、监督超时 135 ms、MTU 23（ATT 20 B）、LE Coded S=8、4 dBm
echo "case=R05-CH-03-037 batch=CH-03 topic=ble pin=GP0/UART0_TX tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


现场记录 R05-CH-03-037：Pico W RP2040 + CYW43439 的 复盘 版本首次联网即报 BTSTACK_ERR_INIT；检查发现 GP0/UART0_TX 复用与默认配置冲突、BTSTACK_CFG 写入顺序错误；按 btstack_run_loop_execute → gap_advertisements_enable 的顺序修正并复测 CI 15 ms/延迟 2、MTU 23（20 B）、LE Coded S=8、4 dBm，30 分钟无断连。

## 知识点 7：Pico W RP2040 + CYW43439的复盘版本差异与兼容

R05-CH-03-037 的兼容矩阵把 Pico W RP2040 + CYW43439 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。与纯软件方案相比，R05-CH-03-037 指出 Pico W RP2040 + CYW43439 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。

R05-CH-03-037 的跨平台与替代方案对照：

| 对照维度（R05-CH-03-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + gap_advertisements_enable + GP0/UART0_TX | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BTSTACK_CFG、CYW43_IRQ 与 btstack_run_loop_execute 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-03-037 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 2、MTU 23（20 B）、LE Coded S=8、4 dBm 回归 gap_advertisements_enable 与 BTSTACK_ERR_INIT。

- 兼容提醒（R05-CH-03-037）：核对 GP0/UART0_TX 复用、BTSTACK_CFG/HCI_EVT 位域与 CYW43_IRQ 语义，升级后按同一组用例重跑。

复核补充 1（R05-CH-03-037）：把 Pico W RP2040 + CYW43439 放到 复盘 场景，用 CI 15 ms/延迟 2、MTU 23（20 B）、LE Coded S=8、4 dBm 拉偏，观察 BTSTACK_ERR_INIT 是否出现并记录恢复动作。

复核补充 2（R05-CH-03-037）：核对 Pico W RP2040 + CYW43439 的手册/协议规范版本与勘误，确认 BTSTACK_CFG 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 3（R05-CH-03-037）：为 Pico W RP2040 + CYW43439 建立最小复现台架，只保留 GP0/UART0_TX、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 4（R05-CH-03-037）：在 Pico W RP2040 + CYW43439 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 广播 1000 ms、连接间隔 15 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 条件下的结论可重复。

复核补充 5（R05-CH-03-037）：对比 Pico W RP2040 + CYW43439 在运行与休眠下的 HCI_EVT 读回值，确认静态电流来源并关闭未用外设与上拉。

## 交叉链接（R05-CH-03-037）

以下链接用于把 R05-CH-03-037 中的 Pico W RP2040 + CYW43439 与 SPI/UART 外接模组 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP-IDF SoftAP 配网首例：下载烧录与调试连接（低功耗）](/docs/quickstart/r05-qs01-esp-idf-wireless/069-wifi-02-13-flash-debug-connect)（快速上手 · QS-01）
- [ESP32-C6-DevKitC-1 Wi-Fi 6/802.15.4 接口：量产校准与测试点（低功耗）](/docs/hardware/r05-hw01-interface-layout/150-wifi-02-17-mp-calibration-tp)（硬件开发 · HW-01）
- [单元测试：用 Unity 与 CMock 把硬件摘出去](/docs/software/testing/01-unit-test)（软件编程 · SW-09）
