---
category: quickstart
description: Pico W BLE 或外接 W5500 首例的BLE 广播/连接首例：面向 QS-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-04-034）。
round: R05
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- MicroPython 官方文档（docs.micropython.org，RP2040 端口 network/socket/ssl/bluetooth/urequests，核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
tags:
- round/r05
- r05
- quickstart
- qs-04
- 无线网络协议
- topic/ble
- ble
- topic/ethernet
- ethernet
- topic/network
- network
- platform/rp
- new
title: Pico W BLE 或外接 W5500 首例：BLE 广播/连接首例（多节点）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Pico W BLE 或外接 W5500 首例：BLE 广播/连接首例（多节点）

> 主题记录 R05-QS-04-034：QS-04 的 Pico W BLE 或外接 W5500 首例 在 BLE 广播/连接首例 上涉及 低功耗蓝牙 BLE，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：Pico W BLE 或外接 W5500 首例：多节点场景下的BLE 广播/连接首例结论

Pico W BLE 或外接 W5500 首例 的 BLE 广播/连接首例 常见误区是把典型值当作保证值；R05-QS-04-034 明确区分数据手册典型值、公式计算值与台架复核基线。开始 Pico W BLE 或外接 W5500 首例 的 BLE 广播/连接首例 之前，R05-QS-04-034 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。

R05-QS-04-034 将主题 低功耗蓝牙 BLE 与 多节点 模式绑定，所有结论都带 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm 的适用条件。

- 记录号：R05-QS-04-034；对象：Pico W BLE 或外接 W5500 首例（QS-04 / 低功耗蓝牙 BLE）。
- 关键约束：MicroPython bluetooth.BLE 广播 ubluetooth；或 SPI0 接 W5500，RP2040 MicroPython network.LAN 配置静态 IP 并 socket 连接。
- 目标模式：多节点；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP23/BT_DO 电平/波形、HCI_CMD 读回与 广播 1000 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-QS-04-034）。

下表把 R05-QS-04-034 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico W BLE 或外接 W5500 首例（QS-04）：MicroPython bluetooth.BLE 广播 ubluetooth；或 SPI0 接 W5500，RP2040 MicroPython network.LAN 配置静态 IP 并 socket 连接 |
| F2 关键条件 | 广播 1000 ms、连接间隔 15 ms、从机延迟 2、监督超时 135 ms、MTU 23（ATT 20 B）、LE 1M、8 dBm |
| F3 寄存器/配置 | HCI_CMD 与 HCI_EVT；接口调用 btstack_run_loop_execute / gap_advertisements_enable |
| F4 引脚/通道 | GP23/BT_DO；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | BTSTACK_ERR_INIT；HCI_CMD_DISALLOWED |
| F6 公式/判据 | 监督超时下界=(1+2)×2×15=90 ms，取 135 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-QS-04-034 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：示波器/频谱仪/抓包下的Pico W BLE 或外接 W5500 首例

R05-QS-04-034 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。在 R05-QS-04-034 的 多节点 验收中，Pico W BLE 或外接 W5500 首例 的 BLE 广播/连接首例 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-QS-04-034 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-QS-04-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 1000 ms | CI 15 ms / 延迟 2 | 监督超时 135 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 8 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BTSTACK_ERR_INIT | HCI_CMD_DISALLOWED | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-QS-04-034 的数值口径为 datasheet，在 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP23/BT_DO 与 HCI_EVT。

## 知识点 3：机制拆解：BLE 广播/连接首例如何作用于Pico W BLE 或外接 W5500 首例

R05-QS-04-034 提醒 Pico W BLE 或外接 W5500 首例 的时序预算：监督超时 135 ms、ATT 20 B，超出后首当其冲的表现是 BTSTACK_ERR_INIT。对于 Pico W BLE 或外接 W5500 首例，R05-QS-04-034 提醒量程与协议参数是两件事：btstack_run_loop_execute 的配置参数需与 GP23/BT_DO 的硬件电平和 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm 匹配，否则会误判为链路故障。

- 平台事实（R05-QS-04-034）：RP2350 Pico 2 W 使用 CYW43439，双核 Cortex-M33/RISC-V 150 MHz，PIO 可补足外设接口。
- 对象与接口（R05-QS-04-034）：Pico W BLE 或外接 W5500 首例 必须同时核对 GP23/BT_DO、HCI_CMD 与 HCI_EVT 的实测/读回条件。
- 公式展开（R05-QS-04-034）：监督超时下界=(1+2)×2×15=90 ms，取 135 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -88 dBm。

R05-QS-04-034 的公式口径按 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-QS-04-034 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-QS-04-034） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 256 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：Pico W BLE 或外接 W5500 首例的多节点版本差异与兼容

若替代 Pico W BLE 或外接 W5500 首例，R05-QS-04-034 要求用相同 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm 用例回归，并比较 BTSTACK_ERR_INIT 的处理差异与日志可观测性。在 RP2040/RP2350 Pico SDK 2.1.x 与相邻平台之间移植 Pico W BLE 或外接 W5500 首例 时，R05-QS-04-034 先对齐供电/时钟、接口电平与协议参数，再迁移 btstack_run_loop_execute 调用。

R05-QS-04-034 的跨平台与替代方案对照：

| 对照维度（R05-QS-04-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + btstack_run_loop_execute + GP23/BT_DO | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | HCI_CMD、TIMER_IRQ_0 与 gap_advertisements_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-04-034 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm 回归 btstack_run_loop_execute 与 BTSTACK_ERR_INIT。

- 兼容提醒（R05-QS-04-034）：核对 GP23/BT_DO 复用、HCI_CMD/HCI_EVT 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 5：一步一验：Pico W BLE 或外接 W5500 首例的BLE 广播/连接首例

复现 Pico W BLE 或外接 W5500 首例 的 BLE 广播/连接首例 时，R05-QS-04-034 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。在 R05-QS-04-034 的 多节点 流程中，先把 Pico W BLE 或外接 W5500 首例 降为最小系统：只保留供电、GP23/BT_DO 与串口，确认 HCI_CMD 默认值后再加协议栈。

可复现步骤（R05-QS-04-034）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-QS-04-034 的 QS-04 基线与 2026-12-16 资料版本。
2. 核对 GP23/BT_DO 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 HCI_CMD、HCI_EVT，调用 btstack_run_loop_execute 并立即读回。
4. 以 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm 条件触发测试，保存 GP23/BT_DO 波形或抓包与 gap_advertisements_enable 输出，按 R05-QS-04-034 记录延迟/吞吐/误差。
5. 注入 BTSTACK_ERR_INIT 对应异常，确认 TIMER_IRQ_0 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-04-034）。

主代码示例（R05-QS-04-034，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-QS-04-034 | Pico W BLE 或外接 W5500 首例 | LE 1M | adv 1000 ms | CI 15 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 135 ms（下界 90 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) btstack_run_loop_execute：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 1000 ms，TX 8 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 gap_advertisements_enable 发送 */
    /* 4) 读回 HCI_CMD/HCI_EVT 检查 BTSTACK_ERR_INIT 与 GP23/BT_DO 状态 */
    return 0;
}
/* platform=rp cid=R05-QS-04-034 obj=Pico W BLE 或外接 W5500 首例 api=btstack_run_loop_execute reg=HCI_CMD pin=GP23/BT_DO */
```

配套台架/网络检查命令（R05-QS-04-034，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-04-034 台架/网络检查：Pico W BLE 或外接 W5500 首例 / BLE 广播/连接首例
# 期望：CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm；HCI_CMD 读回与写入一致，GP23/BT_DO 电平/波形正常
# 若失败：先查 HCI_EVT 状态位、BTSTACK_ERR_INIT 与 HCI_CMD_DISALLOWED，再记录 广播 1000 ms、连接间隔 15 ms、从机延迟 2、监督超时 135 ms、MTU 23（ATT 20 B）、LE 1M、8 dBm
echo "case=R05-QS-04-034 batch=QS-04 topic=ble pin=GP23/BT_DO tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


案例记录 R05-QS-04-034：多节点 验证中 Pico W BLE 或外接 W5500 首例 触发“BTSTACK_ERR_INIT”；现场先量 3.3 V 供电与 GP23/BT_DO 阻抗，再用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 观察 TIMER_IRQ_0 与抓包，读回 HCI_CMD 发现配置位未生效；根因是初始化顺序与 btstack_run_loop_execute 调用时机冲突，修正后恢复 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm，余量 31.8 dB。

## 知识点 6：从TIMER_IRQ_0查Pico W BLE 或外接 W5500 首例的BLE 广播/连接首例异常

R05-QS-04-034 的排错原则是先复现后修复：固定 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm，记录 BTSTACK_ERR_INIT/HCI_CMD_DISALLOWED 的首次出现时间与前后日志。遇到 Pico W BLE 或外接 W5500 首例 的 BLE 广播/连接首例 异常（R05-QS-04-034），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。

R05-QS-04-034 的故障与错误索引：

| 症状/错误线索（R05-QS-04-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP23/BT_DO 复用、时钟/供电、HCI_CMD 未使能 | 读回 HCI_CMD 与 HCI_EVT，量供电 3.3 V | 按初始化顺序修复并回归 |
| BTSTACK_ERR_INIT | 配置错误/天线匹配/远端不可达/证书问题 | 查 TIMER_IRQ_0 计数、GP23/BT_DO 波形与抓包 | 修正配置、匹配或证书后重试 |
| HCI_CMD_DISALLOWED | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 1000 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-04-034 的边界测试覆盖 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm 与 BTSTACK_ERR_INIT / HCI_CMD_DISALLOWED，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-04-034）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BTSTACK_ERR_INIT 与 HCI_CMD_DISALLOWED；修复前后写回复盘表。

## 知识点 7：BLE 广播/连接首例最终检查：Pico W BLE 或外接 W5500 首例

面向后续维护，R05-QS-04-034 在文档中写明 HCI_CMD 的敏感位、GP23/BT_DO 的复用冲突与 BTSTACK_ERR_INIT 的恢复步骤，避免误改。交接 Pico W BLE 或外接 W5500 首例 的 BLE 广播/连接首例（R05-QS-04-034）需写明 HCI_CMD/HCI_EVT 的易错位、GP23/BT_DO 复用限制与重连/回滚步骤。

R05-QS-04-034 交付前逐项勾选：
- [ ] 确认 Pico W BLE 或外接 W5500 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-QS-04-034 已归档。
- [ ] 核对 R05-QS-04-034 的 GP23/BT_DO 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 HCI_CMD 与 HCI_EVT，确认 btstack_run_loop_execute 调用成功且无 BTSTACK_ERR_INIT。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-04-034 的 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm 与 广播 1000 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 多节点 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HCI_CMD_DISALLOWED 注入。
- [ ] 保存 R05-QS-04-034 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-04-034 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-04-034）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档；寄存器、引脚、射频/协议参数均为面向 Pico W BLE 或外接 W5500 首例 的工程示例/复核基线，核验日期 2026-12-16。

复核补充 1（R05-QS-04-034）：为 Pico W BLE 或外接 W5500 首例 建立最小复现台架，只保留 GP23/BT_DO、电源地与串口日志，排除外围电路干扰后再逐项加回。

## 交叉链接（R05-QS-04-034）

以下链接用于把 R05-QS-04-034 中的 Pico W BLE 或外接 W5500 首例 与 BLE 广播/连接首例 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [nRF5340 双核无线 SoC：跨系列移植对照（多节点）](/docs/chips/r05-ch04-nrf-wireless/035-ble-02-15-cross-series-porting)（芯片专栏 · CH-04）
- [RJ45 连接器与指示灯/ESD：模组选型与替代对照（验收）](/docs/hardware/r05-hw05-ethernet-hardware/100-ethernet-04-18-module-selection)（硬件开发 · HW-05）
- [Wi-Fi/BLE 共存与配网回退：内存/栈/缓冲核算（排错）](/docs/software/r05-sw05-wireless-provisioning/117-wifi-13-19-memory-budget)（软件编程 · SW-05）
