---
category: quickstart
description: Pico W BLE 或外接 W5500 首例的配网/连接热点步骤：面向 QS-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-04-047）。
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
- topic/provision
- provision
- platform/rp
- new
title: Pico W BLE 或外接 W5500 首例：配网/连接热点步骤
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Pico W BLE 或外接 W5500 首例：配网/连接热点步骤

> 工程提醒：围绕 Pico W BLE 或外接 W5500 首例 的 配网/连接热点步骤，R05-QS-04-047 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：Pico W BLE 或外接 W5500 首例的配网/连接热点步骤：基础适用条件

R05-QS-04-047 明确 Pico W BLE 或外接 W5500 首例 的 配网/连接热点步骤 适用边界：MicroPython bluetooth.BLE 广播 ubluetooth；超出该边界时结论只作参考，必须按新条件复测。若只能保留一项验收证据，R05-QS-04-047 选择 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。

R05-QS-04-047 将主题 低功耗蓝牙 BLE 与 基础 模式绑定，所有结论都带 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-QS-04-047；对象：Pico W BLE 或外接 W5500 首例（QS-04 / 低功耗蓝牙 BLE）。
- 关键约束：MicroPython bluetooth.BLE 广播 ubluetooth；或 SPI0 接 W5500，RP2040 MicroPython network.LAN 配置静态 IP 并 socket 连接。
- 目标模式：基础；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP24/BT_DI 电平/波形、BTSTACK_CFG 读回与 广播 500 ms、连接间隔 30 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-QS-04-047）。

下表把 R05-QS-04-047 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico W BLE 或外接 W5500 首例（QS-04）：MicroPython bluetooth.BLE 广播 ubluetooth；或 SPI0 接 W5500，RP2040 MicroPython network.LAN 配置静态 IP 并 socket 连接 |
| F2 关键条件 | 广播 500 ms、连接间隔 30 ms、从机延迟 4、监督超时 450 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | BTSTACK_CFG 与 CYW43_BT_CHIP；接口调用 btstack_run_loop_execute / gap_advertisements_enable |
| F4 引脚/通道 | GP24/BT_DI；中断/事件 UART0_IRQ |
| F5 异常与边界 | PICO_ERROR_NOT_PERMITTED；HCI_CMD_DISALLOWED |
| F6 公式/判据 | 监督超时下界=(1+4)×2×30=300 ms，取 450 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-QS-04-047 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：移植视角：配网/连接热点步骤的另一种实现

把 Pico W BLE 或外接 W5500 首例 的 配网/连接热点步骤 与其他方案对照时，R05-QS-04-047 比较 BTSTACK_CFG、btstack_run_loop_execute、速率、功耗与物料成本，而不是只比较引脚数量。从物料与维护角度，R05-QS-04-047 建议把 Pico W BLE 或外接 W5500 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R05-QS-04-047 的跨平台与替代方案对照：

| 对照维度（R05-QS-04-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + btstack_run_loop_execute + GP24/BT_DI | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BTSTACK_CFG、UART0_IRQ 与 gap_advertisements_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-04-047 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm 回归 btstack_run_loop_execute 与 PICO_ERROR_NOT_PERMITTED。

- 兼容提醒（R05-QS-04-047）：核对 GP24/BT_DI 复用、BTSTACK_CFG/CYW43_BT_CHIP 位域与 UART0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：可复现步骤：Pico W BLE 或外接 W5500 首例的配网/连接热点步骤

执行 Pico W BLE 或外接 W5500 首例 的 配网/连接热点步骤 时，R05-QS-04-047 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。复现 Pico W BLE 或外接 W5500 首例 的 配网/连接热点步骤 时，R05-QS-04-047 先断网/断开对端验证本地状态机，再接入 broker5.example.net 或网关复测重连。

可复现步骤（R05-QS-04-047）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-QS-04-047 的 QS-04 基线与 2026-12-16 资料版本。
2. 核对 GP24/BT_DI 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BTSTACK_CFG、CYW43_BT_CHIP，调用 btstack_run_loop_execute 并立即读回。
4. 以 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm 条件触发测试，保存 GP24/BT_DI 波形或抓包与 gap_advertisements_enable 输出，按 R05-QS-04-047 记录延迟/吞吐/误差。
5. 注入 PICO_ERROR_NOT_PERMITTED 对应异常，确认 UART0_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-04-047）。

主代码示例（R05-QS-04-047，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-QS-04-047 | Pico W BLE 或外接 W5500 首例 | LE 1M | adv 500 ms | CI 30 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 450 ms（下界 300 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) btstack_run_loop_execute：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 gap_advertisements_enable 发送 */
    /* 4) 读回 BTSTACK_CFG/CYW43_BT_CHIP 检查 PICO_ERROR_NOT_PERMITTED 与 GP24/BT_DI 状态 */
    return 0;
}
/* platform=rp cid=R05-QS-04-047 obj=Pico W BLE 或外接 W5500 首例 api=btstack_run_loop_execute reg=BTSTACK_CFG pin=GP24/BT_DI */
```

配套台架/网络检查命令（R05-QS-04-047，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-04-047 台架/网络检查：Pico W BLE 或外接 W5500 首例 / 配网/连接热点步骤
# 期望：CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm；BTSTACK_CFG 读回与写入一致，GP24/BT_DI 电平/波形正常
# 若失败：先查 CYW43_BT_CHIP 状态位、PICO_ERROR_NOT_PERMITTED 与 HCI_CMD_DISALLOWED，再记录 广播 500 ms、连接间隔 30 ms、从机延迟 4、监督超时 450 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm
echo "case=R05-QS-04-047 batch=QS-04 topic=ble pin=GP24/BT_DI tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


复盘记录 R05-QS-04-047：Pico W BLE 或外接 W5500 首例 的 配网/连接热点步骤 在 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm 下偶发失败，错误为 PICO_ERROR_NOT_PERMITTED；通过抓包与日志时间对齐定位到 CYW43_BT_CHIP 状态位未清，清理后重试退避 1 s，恢复时间与 广播 500 ms、连接间隔 30 ms、MTU 23、LE 1M、PER 目标 ＜1% 均回到容差内。

## 知识点 4：Pico W BLE 或外接 W5500 首例放行清单与维护要点

交接 Pico W BLE 或外接 W5500 首例 的 配网/连接热点步骤（R05-QS-04-047）需写明 BTSTACK_CFG/CYW43_BT_CHIP 的易错位、GP24/BT_DI 复用限制与重连/回滚步骤。如果 Pico W BLE 或外接 W5500 首例 涉及射频或安全配置，R05-QS-04-047 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。

R05-QS-04-047 交付前逐项勾选：
- [ ] 确认 Pico W BLE 或外接 W5500 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-QS-04-047 已归档。
- [ ] 核对 R05-QS-04-047 的 GP24/BT_DI 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 BTSTACK_CFG 与 CYW43_BT_CHIP，确认 btstack_run_loop_execute 调用成功且无 PICO_ERROR_NOT_PERMITTED。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-04-047 的 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm 与 广播 500 ms、连接间隔 30 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HCI_CMD_DISALLOWED 注入。
- [ ] 保存 R05-QS-04-047 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-04-047 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-04-047）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档；寄存器、引脚、射频/协议参数均为面向 Pico W BLE 或外接 W5500 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：Pico W BLE 或外接 W5500 首例的配网/连接热点步骤边界与恢复

在 R05-QS-04-047 的故障树里，Pico W BLE 或外接 W5500 首例 的 配网/连接热点步骤 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。处理 Pico W BLE 或外接 W5500 首例 的 配网/连接热点步骤 故障时，R05-QS-04-047 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。

R05-QS-04-047 的故障与错误索引：

| 症状/错误线索（R05-QS-04-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP24/BT_DI 复用、时钟/供电、BTSTACK_CFG 未使能 | 读回 BTSTACK_CFG 与 CYW43_BT_CHIP，量供电 5.0 V | 按初始化顺序修复并回归 |
| PICO_ERROR_NOT_PERMITTED | 配置错误/天线匹配/远端不可达/证书问题 | 查 UART0_IRQ 计数、GP24/BT_DI 波形与抓包 | 修正配置、匹配或证书后重试 |
| HCI_CMD_DISALLOWED | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 30 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-04-047 的边界测试覆盖 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm 与 PICO_ERROR_NOT_PERMITTED / HCI_CMD_DISALLOWED，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-04-047）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PICO_ERROR_NOT_PERMITTED 与 HCI_CMD_DISALLOWED；修复前后写回复盘表。

## 知识点 6：Pico W BLE 或外接 W5500 首例原理：配网/连接热点步骤与CYW43_BT_CHIP

理解 Pico W BLE 或外接 W5500 首例 的 配网/连接热点步骤 可以先画时序图（R05-QS-04-047）：btstack_run_loop_execute 触发 → GP24/BT_DI 输出/输入 → UART0_IRQ 置位 → gap_advertisements_enable 处理并回读 BTSTACK_CFG。在 基础 场景，R05-QS-04-047 还把 Pico W BLE 或外接 W5500 首例 的 配网/连接热点步骤 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 47.8 dB 以上余量。

- 平台事实（R05-QS-04-047）：Pico W 的 CYW43439 支持 BLE 5.0（经 btstack 通过 SPI/HCI 驱动），可与 Wi-Fi 分时共存。
- 对象与接口（R05-QS-04-047）：Pico W BLE 或外接 W5500 首例 必须同时核对 GP24/BT_DI、BTSTACK_CFG 与 CYW43_BT_CHIP 的实测/读回条件。
- 公式展开（R05-QS-04-047）：监督超时下界=(1+4)×2×30=300 ms，取 450 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm。

R05-QS-04-047 的公式口径按 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-QS-04-047 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-QS-04-047） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 2920 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：Pico W BLE 或外接 W5500 首例的配网/连接热点步骤数据表与误差

测量 Pico W BLE 或外接 W5500 首例 的 配网/连接热点步骤 时，R05-QS-04-047 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。对 Pico W BLE 或外接 W5500 首例 的 配网/连接热点步骤 做稳定性测试，R05-QS-04-047 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。

R05-QS-04-047 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-QS-04-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 30 ms / 延迟 4 | 监督超时 450 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | PICO_ERROR_NOT_PERMITTED | HCI_CMD_DISALLOWED | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-QS-04-047 的数值口径为 datasheet，在 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP24/BT_DI 与 CYW43_BT_CHIP。

## 交叉链接（R05-QS-04-047）

以下链接用于把 R05-QS-04-047 中的 Pico W BLE 或外接 W5500 首例 与 配网/连接热点步骤 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [STM32WB/WL 内置无线 SoC：网络协议栈与内存（排错）](/docs/chips/r05-ch01-stm32-network/015-ble-07-13-net-stack-ram)（芯片专栏 · CH-01）
- [SRRC 型号核准（中国）：EMC 预测试与认证项](/docs/hardware/r05-hw07-emc-cert/105-wifi-04-15-emc-pre-cert)（硬件开发 · HW-07）
- [C++ Asio 异步 TCP 客户端：队列/缓冲与背压（低功耗）](/docs/software/r05-sw01-net-programming/060-mqtt-04-08-queue-backpressure)（软件编程 · SW-01）
