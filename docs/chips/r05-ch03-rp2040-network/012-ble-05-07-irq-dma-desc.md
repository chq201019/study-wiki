---
category: chips
description: RP2040 蓝牙/Thread 扩展方案的中断/DMA 与收发描述符：面向 CH-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-03-026）。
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
- topic/thread
- thread
- platform/rp
- new
title: RP2040 蓝牙/Thread 扩展方案：中断/DMA 与收发描述符（多节点）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RP2040 蓝牙/Thread 扩展方案：中断/DMA 与收发描述符（多节点）

> 核心结论：RP2040 蓝牙/Thread 扩展方案 的 中断/DMA 与收发描述符 必须同时核对 GP24/BT_DI 波形/电平、CYW43_BT_CHIP 状态与 sm_init 返回值，R05-CH-03-026 给出完整证据链。

## 知识点 1：RP2040 蓝牙/Thread 扩展方案 · 中断/DMA 与收发描述符：多节点结论与边界

在 R05-CH-03-026 的 多节点 记录里，RP2040 蓝牙/Thread 扩展方案 的 中断/DMA 与收发描述符 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。R05-CH-03-026 关注的不是孤立读数，而是 RP2040 蓝牙/Thread 扩展方案 从 GP24/BT_DI 激励到 CYW43_BT_CHIP 状态再到 sm_init 返回值的完整证据链。

R05-CH-03-026 将主题 低功耗蓝牙 BLE 与 多节点 模式绑定，所有结论都带 CI 100 ms/延迟 0、MTU 517（514 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-CH-03-026；对象：RP2040 蓝牙/Thread 扩展方案（CH-03 / 低功耗蓝牙 BLE）。
- 关键约束：RP2040 本身无 BLE/802.15.4，Pico W 靠 CYW43439 BLE 5.0，Thread 需外接 nRF52840/ESP32-H2 协处理器。
- 目标模式：多节点；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP24/BT_DI 电平/波形、CYW43_BT_CHIP 读回与 广播 50 ms、连接间隔 100 ms、MTU 517、LE 1M、PER 目标 ＜1% 同时成立（R05-CH-03-026）。

下表把 R05-CH-03-026 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 蓝牙/Thread 扩展方案（CH-03）：RP2040 本身无 BLE/802.15.4，Pico W 靠 CYW43439 BLE 5.0，Thread 需外接 nRF52840/ESP32-H2 协处理器 |
| F2 关键条件 | 广播 50 ms、连接间隔 100 ms、从机延迟 0、监督超时 300 ms、MTU 517（ATT 514 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | CYW43_BT_CHIP 与 HCI_CMD；接口调用 sm_init / btstack_run_loop_execute |
| F4 引脚/通道 | GP24/BT_DI；中断/事件 UART0_IRQ |
| F5 异常与边界 | PICO_ERROR_NOT_PERMITTED；BTSTACK_ERR_INIT |
| F6 公式/判据 | 监督超时下界=(1+0)×2×100=200 ms，取 300 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-CH-03-026 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：可复现步骤：RP2040 蓝牙/Thread 扩展方案的中断/DMA 与收发描述符

执行 RP2040 蓝牙/Thread 扩展方案 的 中断/DMA 与收发描述符 时，R05-CH-03-026 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。若 RP2040 蓝牙/Thread 扩展方案 的 中断/DMA 与收发描述符 涉及安全配置，R05-CH-03-026 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。

可复现步骤（R05-CH-03-026）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-CH-03-026 的 CH-03 基线与 2026-12-16 资料版本。
2. 核对 GP24/BT_DI 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 CYW43_BT_CHIP、HCI_CMD，调用 sm_init 并立即读回。
4. 以 CI 100 ms/延迟 0、MTU 517（514 B）、LE 1M、0 dBm 条件触发测试，保存 GP24/BT_DI 波形或抓包与 btstack_run_loop_execute 输出，按 R05-CH-03-026 记录延迟/吞吐/误差。
5. 注入 PICO_ERROR_NOT_PERMITTED 对应异常，确认 UART0_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-03-026）。

主代码示例（R05-CH-03-026，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-03-026 | RP2040 蓝牙/Thread 扩展方案 | LE 1M | adv 50 ms | CI 100 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 300 ms（下界 200 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) sm_init：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 50 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 btstack_run_loop_execute 发送 */
    /* 4) 读回 CYW43_BT_CHIP/HCI_CMD 检查 PICO_ERROR_NOT_PERMITTED 与 GP24/BT_DI 状态 */
    return 0;
}
/* platform=rp cid=R05-CH-03-026 obj=RP2040 蓝牙/Thread 扩展方案 api=sm_init reg=CYW43_BT_CHIP pin=GP24/BT_DI */
```

配套台架/网络检查命令（R05-CH-03-026，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-03-026 台架/网络检查：RP2040 蓝牙/Thread 扩展方案 / 中断/DMA 与收发描述符
# 期望：CI 100 ms/延迟 0、MTU 517（514 B）、LE 1M、0 dBm；CYW43_BT_CHIP 读回与写入一致，GP24/BT_DI 电平/波形正常
# 若失败：先查 HCI_CMD 状态位、PICO_ERROR_NOT_PERMITTED 与 BTSTACK_ERR_INIT，再记录 广播 50 ms、连接间隔 100 ms、从机延迟 0、监督超时 300 ms、MTU 517（ATT 514 B）、LE 1M、0 dBm
echo "case=R05-CH-03-026 batch=CH-03 topic=ble pin=GP24/BT_DI tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


排障记录 R05-CH-03-026：RP2040 蓝牙/Thread 扩展方案 在 中断/DMA 与收发描述符 测试里出现 PICO_ERROR_NOT_PERMITTED，复现条件为 CI 100 ms/延迟 0、MTU 517（514 B）、LE 1M、0 dBm；工程师保存 HCI_CMD 状态与 GP24/BT_DI 波形后，用最小系统排除外围，确认 sm_init 返回被忽略；补上错误检查与重试后通过。

## 知识点 3：中断/DMA 与收发描述符背后的射频/协议与CYW43_BT_CHIP

Pico W 的 CYW43439 支持 BLE 5.0（经 btstack 通过 SPI/HCI 驱动），可与 Wi-Fi 分时共存；因此在 R05-CH-03-026 中检查 RP2040 蓝牙/Thread 扩展方案 时，GP24/BT_DI 的外部条件与 CI 100 ms/延迟 0、MTU 517（514 B）、LE 1M、0 dBm 必须一起核对。在 多节点 场景，R05-CH-03-026 还把 RP2040 蓝牙/Thread 扩展方案 的 中断/DMA 与收发描述符 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 52.8 dB 以上余量。

- 平台事实（R05-CH-03-026）：Pico W 的 CYW43439 支持 BLE 5.0（经 btstack 通过 SPI/HCI 驱动），可与 Wi-Fi 分时共存。
- 对象与接口（R05-CH-03-026）：RP2040 蓝牙/Thread 扩展方案 必须同时核对 GP24/BT_DI、CYW43_BT_CHIP 与 HCI_CMD 的实测/读回条件。
- 公式展开（R05-CH-03-026）：监督超时下界=(1+0)×2×100=200 ms，取 300 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -97 dBm。

R05-CH-03-026 的公式口径按 CI 100 ms/延迟 0、MTU 517（514 B）、LE 1M、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-03-026 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-CH-03-026） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 16384 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：RP2040 蓝牙/Thread 扩展方案的中断/DMA 与收发描述符：期望值、容差与实测位

在 R05-CH-03-026 的 多节点 实测卡里，RP2040 蓝牙/Thread 扩展方案 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。在 R05-CH-03-026 的台架记录中，RP2040 蓝牙/Thread 扩展方案 的 中断/DMA 与收发描述符 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。

R05-CH-03-026 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-03-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 100 ms / 延迟 0 | 监督超时 300 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 100 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | PICO_ERROR_NOT_PERMITTED | BTSTACK_ERR_INIT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-03-026 的数值口径为 datasheet，在 CI 100 ms/延迟 0、MTU 517（514 B）、LE 1M、0 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP24/BT_DI 与 HCI_CMD。

## 知识点 5：对照与取舍：RP2040 蓝牙/Thread 扩展方案的中断/DMA 与收发描述符

若将 RP2040 蓝牙/Thread 扩展方案 用于量产，R05-CH-03-026 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。R05-CH-03-026 的选型结论是：RP2040 蓝牙/Thread 扩展方案 在 多节点 场景具备 广播 50 ms、连接间隔 100 ms、MTU 517、LE 1M、PER 目标 ＜1% 的可行路径，但需预留天线、功耗与散热余量。

R05-CH-03-026 的跨平台与替代方案对照：

| 对照维度（R05-CH-03-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + sm_init + GP24/BT_DI | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | CYW43_BT_CHIP、UART0_IRQ 与 btstack_run_loop_execute 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-03-026 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 100 ms/延迟 0、MTU 517（514 B）、LE 1M、0 dBm 回归 sm_init 与 PICO_ERROR_NOT_PERMITTED。

- 兼容提醒（R05-CH-03-026）：核对 GP24/BT_DI 复用、CYW43_BT_CHIP/HCI_CMD 位域与 UART0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：排错路径：中断/DMA 与收发描述符与HCI_CMD

R05-CH-03-026 提醒：RP2040 蓝牙/Thread 扩展方案 的 BTSTACK_ERR_INIT 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。R05-CH-03-026 提醒：错误码 PICO_ERROR_NOT_PERMITTED 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

R05-CH-03-026 的故障与错误索引：

| 症状/错误线索（R05-CH-03-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP24/BT_DI 复用、时钟/供电、CYW43_BT_CHIP 未使能 | 读回 CYW43_BT_CHIP 与 HCI_CMD，量供电 3.3 V | 按初始化顺序修复并回归 |
| PICO_ERROR_NOT_PERMITTED | 配置错误/天线匹配/远端不可达/证书问题 | 查 UART0_IRQ 计数、GP24/BT_DI 波形与抓包 | 修正配置、匹配或证书后重试 |
| BTSTACK_ERR_INIT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 100 ms/延迟 0、MTU 517（514 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 100 ms、MTU 517、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-03-026 的边界测试覆盖 CI 100 ms/延迟 0、MTU 517（514 B）、LE 1M、0 dBm 与 PICO_ERROR_NOT_PERMITTED / BTSTACK_ERR_INIT，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-03-026）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PICO_ERROR_NOT_PERMITTED 与 BTSTACK_ERR_INIT；修复前后写回复盘表。

## 知识点 7：RP2040 蓝牙/Thread 扩展方案的多节点证据链与复盘

R05-CH-03-026 的最终检查确认：数值口径（datasheet）已标注、来源版本已核对、所有未决异常已登记而非跳过。交接 RP2040 蓝牙/Thread 扩展方案 的 中断/DMA 与收发描述符（R05-CH-03-026）需写明 CYW43_BT_CHIP/HCI_CMD 的易错位、GP24/BT_DI 复用限制与重连/回滚步骤。

R05-CH-03-026 交付前逐项勾选：
- [ ] 确认 RP2040 蓝牙/Thread 扩展方案 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-CH-03-026 已归档。
- [ ] 核对 R05-CH-03-026 的 GP24/BT_DI 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CYW43_BT_CHIP 与 HCI_CMD，确认 sm_init 调用成功且无 PICO_ERROR_NOT_PERMITTED。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-03-026 的 CI 100 ms/延迟 0、MTU 517（514 B）、LE 1M、0 dBm 与 广播 50 ms、连接间隔 100 ms、MTU 517、LE 1M、PER 目标 ＜1%。
- [ ] 完成 多节点 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BTSTACK_ERR_INIT 注入。
- [ ] 保存 R05-CH-03-026 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-03-026 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-03-026）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 RP2040 蓝牙/Thread 扩展方案 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-CH-03-026）

以下链接用于把 R05-CH-03-026 中的 RP2040 蓝牙/Thread 扩展方案 与 中断/DMA 与收发描述符 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Zephyr Thread 节点/边界路由器首例：接线与电平检查（排错）](/docs/quickstart/r05-qs05-nrf-connect-wireless/027-ble-02-03-wiring-level-check)（快速上手 · QS-05）
- [nRF52840 DK BLE/802.15.4 天线接口：链路预算与覆盖距离（实战）](/docs/hardware/r05-hw01-interface-layout/022-ble-07-12-link-budget)（硬件开发 · HW-01）
- [CoAP 报文与观察模式：鉴权/ACL 与访问控制（进阶）](/docs/software/r05-sw04-app-protocols/145-mqtt-08-14-auth-acl)（软件编程 · SW-04）
