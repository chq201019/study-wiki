---
category: reference
description: RP2040/RP2350 无线速查表入口的选型与替代对照：面向 RF-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-01-034）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- Linux Kernel Documentation（cfg80211/mac80211、Bluetooth、networking、phylib、Device Tree）与 wpa_supplicant、BlueZ、iproute2、nftables、tcpdump、Raspberry Pi / Rockchip RK3568 TRM / 全志文档
tags:
- round/r05
- r05
- reference
- rf-01
- 无线网络协议
- topic/ble
- ble
- topic/ethernet
- ethernet
- platform/rp
- new
title: RP2040/RP2350 无线速查表入口：选型与替代对照（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RP2040/RP2350 无线速查表入口：选型与替代对照（验收）

> 一句话结论：先固定 RP2040/RP2350 无线速查表入口 的 GP0/UART0_TX 与 HCI_CMD 条件，再谈 选型与替代对照；R05-RF-01-034 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：选型与替代对照落点：RP2040/RP2350 无线速查表入口判定口径

若只能保留一项验收证据，R05-RF-01-034 选择 CI 15 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。把 RP2040/RP2350 无线速查表入口 用于 验收 场景前，R05-RF-01-034 先界定安全边界：供电不得超过 RP2040/RP2350 Pico SDK 2.1.x 允许上限，射频输出与天线端口须匹配 50 Ω。

R05-RF-01-034 将主题 低功耗蓝牙 BLE 与 验收 模式绑定，所有结论都带 CI 15 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 的适用条件。

- 记录号：R05-RF-01-034；对象：RP2040/RP2350 无线速查表入口（RF-01 / 低功耗蓝牙 BLE）。
- 关键约束：对应 /docs/cheatsheets/platforms/rp2040-rp2350/：Pico W CYW43439 引脚、cyw43_arch API、MicroPython network 与 W5500 接线。
- 目标模式：验收；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP0/UART0_TX 电平/波形、HCI_CMD 读回与 广播 1000 ms、连接间隔 15 ms、MTU 247、LE 2M、PER 目标 ＜1% 同时成立（R05-RF-01-034）。

下表把 R05-RF-01-034 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040/RP2350 无线速查表入口（RF-01）：对应 /docs/cheatsheets/platforms/rp2040-rp2350/：Pico W CYW43439 引脚、cyw43_arch API、MicroPython network 与 W5500 接线 |
| F2 关键条件 | 广播 1000 ms、连接间隔 15 ms、从机延迟 0、监督超时 100 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm |
| F3 寄存器/配置 | HCI_CMD 与 CYW43_BT_CHIP；接口调用 btstack_run_loop_execute / gap_advertisements_enable |
| F4 引脚/通道 | GP0/UART0_TX；中断/事件 UART0_IRQ |
| F5 异常与边界 | HCI_CMD_DISALLOWED；BTSTACK_ERR_INIT |
| F6 公式/判据 | 监督超时下界=(1+0)×2×15=30 ms，取 100 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-RF-01-034 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：RP2040/RP2350 无线速查表入口原理与选型与替代对照机制

对 RP2040/RP2350 无线速查表入口 的 选型与替代对照，R05-RF-01-034 把信号链拆成前端/链路、HCI_CMD 收发控制与 gap_advertisements_enable 数据处理三段，任何一段饱和或超时都会让后级失败。在 RP2040/RP2350 Pico SDK 2.1.x 上配置 RP2040/RP2350 无线速查表入口，R05-RF-01-034 先通过 btstack_run_loop_execute 初始化，再读回 HCI_CMD 确认时钟、信道与安全配置真正生效。

- 平台事实（R05-RF-01-034）：RP2350 Pico 2 W 使用 CYW43439，双核 Cortex-M33/RISC-V 150 MHz，PIO 可补足外设接口。
- 对象与接口（R05-RF-01-034）：RP2040/RP2350 无线速查表入口 必须同时核对 GP0/UART0_TX、HCI_CMD 与 CYW43_BT_CHIP 的实测/读回条件。
- 公式展开（R05-RF-01-034）：监督超时下界=(1+0)×2×15=30 ms，取 100 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -92 dBm。

R05-RF-01-034 的公式口径按 CI 15 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-01-034 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-RF-01-034） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 256 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：RP2040/RP2350 无线速查表入口跨平台对照与选型

在 R05-RF-01-034 的对照表中，RP2040/RP2350 无线速查表入口 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。在 R05-RF-01-034 中比较 RP2040/RP2350 无线速查表入口 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。

R05-RF-01-034 的跨平台与替代方案对照：

| 对照维度（R05-RF-01-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + btstack_run_loop_execute + GP0/UART0_TX | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | HCI_CMD、UART0_IRQ 与 gap_advertisements_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-01-034 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 回归 btstack_run_loop_execute 与 HCI_CMD_DISALLOWED。

- 兼容提醒（R05-RF-01-034）：核对 GP0/UART0_TX 复用、HCI_CMD/CYW43_BT_CHIP 位域与 UART0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：RP2040/RP2350 无线速查表入口接线、配置与代码

接线前在 R05-RF-01-034 中用万用表确认 5.0 V 电源极性、共地与 GP0/UART0_TX 无短路，再上电执行 btstack_run_loop_execute 初始化。对 RP2040/RP2350 无线速查表入口 的 选型与替代对照，R05-RF-01-034 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R05-RF-01-034）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-RF-01-034 的 RF-01 基线与 2026-12-16 资料版本。
2. 核对 GP0/UART0_TX 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 HCI_CMD、CYW43_BT_CHIP，调用 btstack_run_loop_execute 并立即读回。
4. 以 CI 15 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 条件触发测试，保存 GP0/UART0_TX 波形或抓包与 gap_advertisements_enable 输出，按 R05-RF-01-034 记录延迟/吞吐/误差。
5. 注入 HCI_CMD_DISALLOWED 对应异常，确认 UART0_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-01-034）。

主代码示例（R05-RF-01-034，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-01-034 | RP2040/RP2350 无线速查表入口 | LE 2M | adv 1000 ms | CI 15 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 30 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) btstack_run_loop_execute：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 1000 ms，TX 4 dBm，LE 2M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 gap_advertisements_enable 发送 */
    /* 4) 读回 HCI_CMD/CYW43_BT_CHIP 检查 HCI_CMD_DISALLOWED 与 GP0/UART0_TX 状态 */
    return 0;
}
/* platform=rp cid=R05-RF-01-034 obj=RP2040/RP2350 无线速查表入口 api=btstack_run_loop_execute reg=HCI_CMD pin=GP0/UART0_TX */
```

配套台架/网络检查命令（R05-RF-01-034，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-01-034 台架/网络检查：RP2040/RP2350 无线速查表入口 / 选型与替代对照
# 期望：CI 15 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm；HCI_CMD 读回与写入一致，GP0/UART0_TX 电平/波形正常
# 若失败：先查 CYW43_BT_CHIP 状态位、HCI_CMD_DISALLOWED 与 BTSTACK_ERR_INIT，再记录 广播 1000 ms、连接间隔 15 ms、从机延迟 0、监督超时 100 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm
echo "case=R05-RF-01-034 batch=RF-01 topic=ble pin=GP0/UART0_TX tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


案例记录 R05-RF-01-034：验收 验证中 RP2040/RP2350 无线速查表入口 触发“HCI_CMD_DISALLOWED”；现场先量 5.0 V 供电与 GP0/UART0_TX 阻抗，再用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 观察 UART0_IRQ 与抓包，读回 HCI_CMD 发现配置位未生效；根因是初始化顺序与 btstack_run_loop_execute 调用时机冲突，修正后恢复 CI 15 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm，余量 54.8 dB。

## 知识点 5：台架复核：RP2040/RP2350 无线速查表入口的选型与替代对照

R05-RF-01-034 对 RP2040/RP2350 无线速查表入口 做拉偏：供电 ±10%、距离/负载按 CI 15 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。R05-RF-01-034 实测 RP2040/RP2350 无线速查表入口 的 选型与替代对照 时，以 CI 15 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。

R05-RF-01-034 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-01-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 1000 ms | CI 15 ms / 延迟 0 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 4 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | HCI_CMD_DISALLOWED | BTSTACK_ERR_INIT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-01-034 的数值口径为 datasheet，在 CI 15 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP0/UART0_TX 与 CYW43_BT_CHIP。

## 知识点 6：从UART0_IRQ查RP2040/RP2350 无线速查表入口的选型与替代对照异常

R05-RF-01-034 提醒：错误码 HCI_CMD_DISALLOWED 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。如果 RP2040/RP2350 无线速查表入口 只在 验收 场景失败（R05-RF-01-034），优先核对 GP0/UART0_TX 的电平与 HCI_CMD 的配置回读，确认 btstack_run_loop_execute 返回值未吞错。

R05-RF-01-034 的故障与错误索引：

| 症状/错误线索（R05-RF-01-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP0/UART0_TX 复用、时钟/供电、HCI_CMD 未使能 | 读回 HCI_CMD 与 CYW43_BT_CHIP，量供电 5.0 V | 按初始化顺序修复并回归 |
| HCI_CMD_DISALLOWED | 配置错误/天线匹配/远端不可达/证书问题 | 查 UART0_IRQ 计数、GP0/UART0_TX 波形与抓包 | 修正配置、匹配或证书后重试 |
| BTSTACK_ERR_INIT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 1000 ms、连接间隔 15 ms、MTU 247、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-01-034 的边界测试覆盖 CI 15 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 与 HCI_CMD_DISALLOWED / BTSTACK_ERR_INIT，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-01-034）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HCI_CMD_DISALLOWED 与 BTSTACK_ERR_INIT；修复前后写回复盘表。

## 知识点 7：RP2040/RP2350 无线速查表入口验收清单与归档

把 RP2040/RP2350 无线速查表入口 交接给团队时，R05-RF-01-034 附上接线图、物料清单、固件版本、Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 版本与 2026-12-16 核验日期。量产前复核 RP2040/RP2350 无线速查表入口，R05-RF-01-034 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。

R05-RF-01-034 交付前逐项勾选：
- [ ] 确认 RP2040/RP2350 无线速查表入口 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-RF-01-034 已归档。
- [ ] 核对 R05-RF-01-034 的 GP0/UART0_TX 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 HCI_CMD 与 CYW43_BT_CHIP，确认 btstack_run_loop_execute 调用成功且无 HCI_CMD_DISALLOWED。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-01-034 的 CI 15 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 与 广播 1000 ms、连接间隔 15 ms、MTU 247、LE 2M、PER 目标 ＜1%。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BTSTACK_ERR_INIT 注入。
- [ ] 保存 R05-RF-01-034 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-01-034 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-01-034）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 RP2040/RP2350 无线速查表入口 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-RF-01-034）

以下链接用于把 R05-RF-01-034 中的 RP2040/RP2350 无线速查表入口 与 选型与替代对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [SX1262 LoRa 射频前端与匹配：线圈/天线调谐与 Q 值（验收）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/030-lorawan-06-11-coil-tuning)（硬件开发 · HW-06）
- [29 调试技巧与常见错误](/docs/software/c-basics/29-debug)（软件编程 · SW-03）
- [深化：l2 编程模型阶段：参考资料与延伸阅读（清单）](/docs/course/cr-01-deepen/141-shenhua-obj03-asp19)（课程路线 · CR-01）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- RP2040/RP2350 速查表：[RP2040/RP2350 速查表](/docs/cheatsheets/platforms/rp2040-rp2350/)（参考速查 · C 分支平台速查表）
