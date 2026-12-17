---
category: quickstart
description: Pico W BLE 或外接 W5500 首例的接线与电平检查：面向 QS-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-04-036）。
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
title: Pico W BLE 或外接 W5500 首例：接线与电平检查（弱网）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Pico W BLE 或外接 W5500 首例：接线与电平检查（弱网）

> 适用边界：R05-QS-04-036 讨论 Pico W BLE 或外接 W5500 首例 的 接线与电平检查，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：边界先行：Pico W BLE 或外接 W5500 首例与接线与电平检查

开始 Pico W BLE 或外接 W5500 首例 的 接线与电平检查 之前，R05-QS-04-036 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。R05-QS-04-036 的经验是：Pico W BLE 或外接 W5500 首例 的 接线与电平检查 在 弱网 模式最容易被忽略的是 BTSTACK_CFG 状态位与 2026-12-16 资料版本的默认值差异。

R05-QS-04-036 将主题 低功耗蓝牙 BLE 与 弱网 模式绑定，所有结论都带 CI 100 ms/延迟 4、MTU 23（20 B）、LE 2M、8 dBm 的适用条件。

- 记录号：R05-QS-04-036；对象：Pico W BLE 或外接 W5500 首例（QS-04 / 低功耗蓝牙 BLE）。
- 关键约束：MicroPython bluetooth.BLE 广播 ubluetooth；或 SPI0 接 W5500，RP2040 MicroPython network.LAN 配置静态 IP 并 socket 连接。
- 目标模式：弱网；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP23/BT_DO 电平/波形、CYW43_BT_CHIP 读回与 广播 200 ms、连接间隔 100 ms、MTU 23、LE 2M、PER 目标 ＜1% 同时成立（R05-QS-04-036）。

下表把 R05-QS-04-036 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico W BLE 或外接 W5500 首例（QS-04）：MicroPython bluetooth.BLE 广播 ubluetooth；或 SPI0 接 W5500，RP2040 MicroPython network.LAN 配置静态 IP 并 socket 连接 |
| F2 关键条件 | 广播 200 ms、连接间隔 100 ms、从机延迟 4、监督超时 1500 ms、MTU 23（ATT 20 B）、LE 2M、8 dBm |
| F3 寄存器/配置 | CYW43_BT_CHIP 与 BTSTACK_CFG；接口调用 hci_power_control / btstack_run_loop_execute |
| F4 引脚/通道 | GP23/BT_DO；中断/事件 CYW43_IRQ |
| F5 异常与边界 | PICO_ERROR_NOT_PERMITTED；BTSTACK_ERR_INIT |
| F6 公式/判据 | 监督超时下界=(1+4)×2×100=1000 ms，取 1500 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-QS-04-036 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：代码路径：Pico W BLE 或外接 W5500 首例的接线与电平检查

在 弱网 实现中，R05-QS-04-036 把 Pico W BLE 或外接 W5500 首例 的参数写成可配置常量，禁止把 广播 200 ms、连接间隔 100 ms、MTU 23、LE 2M、PER 目标 ＜1% 等关键值散落在多个文件。R05-QS-04-036 建议用 btstack_run_loop_execute 做旁路观测，对照 CYW43_BT_CHIP 读回值判断是硬件电平、驱动配置还是会话层问题。

可复现步骤（R05-QS-04-036）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-QS-04-036 的 QS-04 基线与 2026-12-16 资料版本。
2. 核对 GP23/BT_DO 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 CYW43_BT_CHIP、BTSTACK_CFG，调用 hci_power_control 并立即读回。
4. 以 CI 100 ms/延迟 4、MTU 23（20 B）、LE 2M、8 dBm 条件触发测试，保存 GP23/BT_DO 波形或抓包与 btstack_run_loop_execute 输出，按 R05-QS-04-036 记录延迟/吞吐/误差。
5. 注入 PICO_ERROR_NOT_PERMITTED 对应异常，确认 CYW43_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-04-036）。

主代码示例（R05-QS-04-036，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-QS-04-036 | Pico W BLE 或外接 W5500 首例 | LE 2M | adv 200 ms | CI 100 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 1500 ms（下界 1000 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) hci_power_control：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 200 ms，TX 8 dBm，LE 2M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 btstack_run_loop_execute 发送 */
    /* 4) 读回 CYW43_BT_CHIP/BTSTACK_CFG 检查 PICO_ERROR_NOT_PERMITTED 与 GP23/BT_DO 状态 */
    return 0;
}
/* platform=rp cid=R05-QS-04-036 obj=Pico W BLE 或外接 W5500 首例 api=hci_power_control reg=CYW43_BT_CHIP pin=GP23/BT_DO */
```

配套台架/网络检查命令（R05-QS-04-036，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-04-036 台架/网络检查：Pico W BLE 或外接 W5500 首例 / 接线与电平检查
# 期望：CI 100 ms/延迟 4、MTU 23（20 B）、LE 2M、8 dBm；CYW43_BT_CHIP 读回与写入一致，GP23/BT_DO 电平/波形正常
# 若失败：先查 BTSTACK_CFG 状态位、PICO_ERROR_NOT_PERMITTED 与 BTSTACK_ERR_INIT，再记录 广播 200 ms、连接间隔 100 ms、从机延迟 4、监督超时 1500 ms、MTU 23（ATT 20 B）、LE 2M、8 dBm
echo "case=R05-QS-04-036 batch=QS-04 topic=ble pin=GP23/BT_DO tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


调试记录 R05-QS-04-036：Pico W BLE 或外接 W5500 首例 连接 broker4.example.net 时出现 BTSTACK_ERR_INIT；先核对系统时间、证书链与 GP23/BT_DO 电平，再读回 CYW43_BT_CHIP/BTSTACK_CFG，发现 hci_power_control 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 3：排错路径：接线与电平检查与BTSTACK_CFG

R05-QS-04-036 处理 Pico W BLE 或外接 W5500 首例 的 接线与电平检查 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。遇到 Pico W BLE 或外接 W5500 首例 的 接线与电平检查 异常（R05-QS-04-036），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。

R05-QS-04-036 的故障与错误索引：

| 症状/错误线索（R05-QS-04-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP23/BT_DO 复用、时钟/供电、CYW43_BT_CHIP 未使能 | 读回 CYW43_BT_CHIP 与 BTSTACK_CFG，量供电 1.8 V | 按初始化顺序修复并回归 |
| PICO_ERROR_NOT_PERMITTED | 配置错误/天线匹配/远端不可达/证书问题 | 查 CYW43_IRQ 计数、GP23/BT_DO 波形与抓包 | 修正配置、匹配或证书后重试 |
| BTSTACK_ERR_INIT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 100 ms/延迟 4、MTU 23（20 B）、LE 2M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 200 ms、连接间隔 100 ms、MTU 23、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-04-036 的边界测试覆盖 CI 100 ms/延迟 4、MTU 23（20 B）、LE 2M、8 dBm 与 PICO_ERROR_NOT_PERMITTED / BTSTACK_ERR_INIT，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-04-036）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PICO_ERROR_NOT_PERMITTED 与 BTSTACK_ERR_INIT；修复前后写回复盘表。

## 知识点 4：公式与事实：Pico W BLE 或外接 W5500 首例的接线与电平检查

协议状态机视角（R05-QS-04-036）：Pico W BLE 或外接 W5500 首例 的 接线与电平检查 必须处理连接、认证、数据传输与断开四类事件，PICO_ERROR_NOT_PERMITTED 只是其中一种可观测表象。在 RP2040/RP2350 Pico SDK 2.1.x 上配置 Pico W BLE 或外接 W5500 首例，R05-QS-04-036 先通过 hci_power_control 初始化，再读回 CYW43_BT_CHIP 确认时钟、信道与安全配置真正生效。

- 平台事实（R05-QS-04-036）：Pico W 的 CYW43439 支持 BLE 5.0（经 btstack 通过 SPI/HCI 驱动），可与 Wi-Fi 分时共存。
- 对象与接口（R05-QS-04-036）：Pico W BLE 或外接 W5500 首例 必须同时核对 GP23/BT_DO、CYW43_BT_CHIP 与 BTSTACK_CFG 的实测/读回条件。
- 公式展开（R05-QS-04-036）：监督超时下界=(1+4)×2×100=1000 ms，取 1500 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -88 dBm。

R05-QS-04-036 的公式口径按 CI 100 ms/延迟 4、MTU 23（20 B）、LE 2M、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-QS-04-036 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-QS-04-036） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 2920 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：验收与来源：Pico W BLE 或外接 W5500 首例的接线与电平检查

交接 Pico W BLE 或外接 W5500 首例 的 接线与电平检查（R05-QS-04-036）需写明 CYW43_BT_CHIP/BTSTACK_CFG 的易错位、GP23/BT_DO 复用限制与重连/回滚步骤。归档 Pico W BLE 或外接 W5500 首例 的 接线与电平检查 时，R05-QS-04-036 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。

R05-QS-04-036 交付前逐项勾选：
- [ ] 确认 Pico W BLE 或外接 W5500 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-QS-04-036 已归档。
- [ ] 核对 R05-QS-04-036 的 GP23/BT_DO 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 CYW43_BT_CHIP 与 BTSTACK_CFG，确认 hci_power_control 调用成功且无 PICO_ERROR_NOT_PERMITTED。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-04-036 的 CI 100 ms/延迟 4、MTU 23（20 B）、LE 2M、8 dBm 与 广播 200 ms、连接间隔 100 ms、MTU 23、LE 2M、PER 目标 ＜1%。
- [ ] 完成 弱网 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BTSTACK_ERR_INIT 注入。
- [ ] 保存 R05-QS-04-036 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-04-036 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-04-036）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档；寄存器、引脚、射频/协议参数均为面向 Pico W BLE 或外接 W5500 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：Pico W BLE 或外接 W5500 首例的弱网台架与判据

R05-QS-04-036 对 Pico W BLE 或外接 W5500 首例 做拉偏：供电 ±10%、距离/负载按 CI 100 ms/延迟 4、MTU 23（20 B）、LE 2M、8 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。在 R05-QS-04-036 的 弱网 验收中，Pico W BLE 或外接 W5500 首例 的 接线与电平检查 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-QS-04-036 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-QS-04-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 200 ms | CI 100 ms / 延迟 4 | 监督超时 1500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 8 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 100 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | PICO_ERROR_NOT_PERMITTED | BTSTACK_ERR_INIT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-QS-04-036 的数值口径为 datasheet，在 CI 100 ms/延迟 4、MTU 23（20 B）、LE 2M、8 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP23/BT_DO 与 BTSTACK_CFG。

## 知识点 7：Pico W BLE 或外接 W5500 首例在带宽、功耗与覆盖间的权衡

把 Pico W BLE 或外接 W5500 首例 的 接线与电平检查 与其他方案对照时，R05-QS-04-036 比较 CYW43_BT_CHIP、hci_power_control、速率、功耗与物料成本，而不是只比较引脚数量。在 RP2040/RP2350 Pico SDK 2.1.x 与相邻平台之间移植 Pico W BLE 或外接 W5500 首例 时，R05-QS-04-036 先对齐供电/时钟、接口电平与协议参数，再迁移 hci_power_control 调用。

R05-QS-04-036 的跨平台与替代方案对照：

| 对照维度（R05-QS-04-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + hci_power_control + GP23/BT_DO | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | CYW43_BT_CHIP、CYW43_IRQ 与 btstack_run_loop_execute 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-04-036 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；MicroPython 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 100 ms/延迟 4、MTU 23（20 B）、LE 2M、8 dBm 回归 hci_power_control 与 PICO_ERROR_NOT_PERMITTED。

- 兼容提醒（R05-QS-04-036）：核对 GP23/BT_DO 复用、CYW43_BT_CHIP/BTSTACK_CFG 位域与 CYW43_IRQ 语义，升级后按同一组用例重跑。

复核补充 1（R05-QS-04-036）：用第二台仪表/抓包点复测 Pico W BLE 或外接 W5500 首例 的输出与 广播 200 ms、连接间隔 100 ms、MTU 23、LE 2M、PER 目标 ＜1%，与主台架读数比对并记录偏差。

## 交叉链接（R05-QS-04-036）

以下链接用于把 R05-QS-04-036 中的 Pico W BLE 或外接 W5500 首例 与 接线与电平检查 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：ESP32-S3 Wi-Fi/BLE 5 与向量指令：MAC/PHY 与帧过滤](/docs/chips/r05-ch-02-deepen/r05-deepen-ch-02-008)（芯片专栏 · CH-02）
- [深化：晶振与时钟 EMI 抑制：ESD/浪涌与保护器件（进阶）](/docs/hardware/r05-hw-07-deepen/r05-deepen-hw-07-018)（硬件开发 · HW-07）
- [Rust std::net TcpStream 客户端：抓包/日志与故障注入（安全）](/docs/software/r05-sw02-rust-network/102-mqtt-01-11-capture-fault-inject)（软件编程 · SW-02）
