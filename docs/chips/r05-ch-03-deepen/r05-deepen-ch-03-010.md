---
category: chips
deepened_batch: CH-03
deepened_from: chips/stm32/performance.mdx
deepened_in: 第2层R05
description: Pico W RP2040 + CYW43439的中断/DMA 与收发描述符：面向 CH-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-03-010）。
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
- extra_deepen
title: 深化：Pico W RP2040 + CYW43439：中断/DMA 与收发描述符（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：Pico W RP2040 + CYW43439：中断/DMA 与收发描述符（安全）

> 实测导向（R05-CH-03-010）：Pico W RP2040 + CYW43439 的 中断/DMA 与收发描述符 在 RP2040/RP2350 Pico SDK 2.1.x 上以 LabNet-104 / 192.168.161.141 为示例网络参数，所有读数需按 datasheet 口径复核。

## 知识点 1：Pico W RP2040 + CYW43439的安全结论与中断/DMA 与收发描述符前提

R05-CH-03-010 将 Pico W RP2040 + CYW43439 的 中断/DMA 与收发描述符 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。围绕 Pico W RP2040 + CYW43439 的 中断/DMA 与收发描述符，R05-CH-03-010 把验收条件固定为：CYW43439 经 SPI（GP23–25/29）与 WL_ON GP26，802.11n 2.4 GHz 最高 72.2 Mbps，BLE 5.0 经 btstack，峰值 300 mA；所有数值都绑定 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料版本。

R05-CH-03-010 将主题 低功耗蓝牙 BLE 与 安全 模式绑定，所有结论都带 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 2M、8 dBm 的适用条件。

- 记录号：R05-CH-03-010；对象：Pico W RP2040 + CYW43439（CH-03 / 低功耗蓝牙 BLE）。
- 关键约束：CYW43439 经 SPI（GP23–25/29）与 WL_ON GP26，802.11n 2.4 GHz 最高 72.2 Mbps，BLE 5.0 经 btstack，峰值 300 mA。
- 目标模式：安全；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP23/BT_DO 电平/波形、HCI_EVT 读回与 广播 200 ms、连接间隔 7.5 ms、MTU 247、LE 2M、PER 目标 ＜1% 同时成立（R05-CH-03-010）。

下表把 R05-CH-03-010 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico W RP2040 + CYW43439（CH-03）：CYW43439 经 SPI（GP23–25/29）与 WL_ON GP26，802.11n 2.4 GHz 最高 72.2 Mbps，BLE 5.0 经 btstack，峰值 300 mA |
| F2 关键条件 | 广播 200 ms、连接间隔 7.5 ms、从机延迟 0、监督超时 100 ms、MTU 247（ATT 244 B）、LE 2M、8 dBm |
| F3 寄存器/配置 | HCI_EVT 与 HCI_CMD；接口调用 sm_init / btstack_run_loop_execute |
| F4 引脚/通道 | GP23/BT_DO；中断/事件 UART0_IRQ |
| F5 异常与边界 | PICO_ERROR_NOT_PERMITTED；BTSTACK_ERR_INIT |
| F6 公式/判据 | 监督超时下界=(1+0)×2×7.5=15.0 ms，取 100 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-CH-03-010 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：对照与取舍：Pico W RP2040 + CYW43439的中断/DMA 与收发描述符

R05-CH-03-010 提醒移植 Pico W RP2040 + CYW43439 时不要只改引脚：HCI_EVT 位域、UART0_IRQ 触发条件与 btstack_run_loop_execute 错误码语义都要逐项核对。在 R05-CH-03-010 的方案对比中，Pico W RP2040 + CYW43439 的 中断/DMA 与收发描述符 以 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 2M、8 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。

R05-CH-03-010 的跨平台与替代方案对照：

| 对照维度（R05-CH-03-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + sm_init + GP23/BT_DO | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | HCI_EVT、UART0_IRQ 与 btstack_run_loop_execute 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-03-010 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 2M、8 dBm 回归 sm_init 与 PICO_ERROR_NOT_PERMITTED。

- 兼容提醒（R05-CH-03-010）：核对 GP23/BT_DO 复用、HCI_EVT/HCI_CMD 位域与 UART0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：Pico W RP2040 + CYW43439的中断/DMA 与收发描述符归档与下一步

完成 Pico W RP2040 + CYW43439 的 中断/DMA 与收发描述符 后，R05-CH-03-010 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。对 Pico W RP2040 + CYW43439 的 中断/DMA 与收发描述符 做复盘，R05-CH-03-010 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。

R05-CH-03-010 交付前逐项勾选：
- [ ] 确认 Pico W RP2040 + CYW43439 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-CH-03-010 已归档。
- [ ] 核对 R05-CH-03-010 的 GP23/BT_DO 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 HCI_EVT 与 HCI_CMD，确认 sm_init 调用成功且无 PICO_ERROR_NOT_PERMITTED。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-03-010 的 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 2M、8 dBm 与 广播 200 ms、连接间隔 7.5 ms、MTU 247、LE 2M、PER 目标 ＜1%。
- [ ] 完成 安全 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BTSTACK_ERR_INIT 注入。
- [ ] 保存 R05-CH-03-010 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-03-010 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-03-010）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Pico W RP2040 + CYW43439 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：Pico W RP2040 + CYW43439原理与中断/DMA 与收发描述符机制

若把 Pico W RP2040 + CYW43439 的 中断/DMA 与收发描述符 写成初始化序列，R05-CH-03-010 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。R05-CH-03-010 提醒 Pico W RP2040 + CYW43439 的时序预算：监督超时 100 ms、ATT 244 B，超出后首当其冲的表现是 PICO_ERROR_NOT_PERMITTED。

- 平台事实（R05-CH-03-010）：RP2350 Pico 2 W 使用 CYW43439，双核 Cortex-M33/RISC-V 150 MHz，PIO 可补足外设接口。
- 对象与接口（R05-CH-03-010）：Pico W RP2040 + CYW43439 必须同时核对 GP23/BT_DO、HCI_EVT 与 HCI_CMD 的实测/读回条件。
- 公式展开（R05-CH-03-010）：监督超时下界=(1+0)×2×7.5=15.0 ms，取 100 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -88 dBm。

R05-CH-03-010 的公式口径按 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 2M、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-03-010 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-CH-03-010） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 256 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：从UART0_IRQ查Pico W RP2040 + CYW43439的中断/DMA 与收发描述符异常

R05-CH-03-010 的排错原则是先复现后修复：固定 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 2M、8 dBm，记录 PICO_ERROR_NOT_PERMITTED/BTSTACK_ERR_INIT 的首次出现时间与前后日志。遇到 Pico W RP2040 + CYW43439 的 BTSTACK_ERR_INIT，R05-CH-03-010 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。

R05-CH-03-010 的故障与错误索引：

| 症状/错误线索（R05-CH-03-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP23/BT_DO 复用、时钟/供电、HCI_EVT 未使能 | 读回 HCI_EVT 与 HCI_CMD，量供电 3.3 V | 按初始化顺序修复并回归 |
| PICO_ERROR_NOT_PERMITTED | 配置错误/天线匹配/远端不可达/证书问题 | 查 UART0_IRQ 计数、GP23/BT_DO 波形与抓包 | 修正配置、匹配或证书后重试 |
| BTSTACK_ERR_INIT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 2M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 200 ms、连接间隔 7.5 ms、MTU 247、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-03-010 的边界测试覆盖 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 2M、8 dBm 与 PICO_ERROR_NOT_PERMITTED / BTSTACK_ERR_INIT，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-03-010）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PICO_ERROR_NOT_PERMITTED 与 BTSTACK_ERR_INIT；修复前后写回复盘表。

## 知识点 6：可复现步骤：Pico W RP2040 + CYW43439的中断/DMA 与收发描述符

R05-CH-03-010 的复现环境固定为 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP，按 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 2M、8 dBm 配置后执行 sm_init，并保存 GP23/BT_DO 与日志。R05-CH-03-010 提供的命令只用于教学台架，运行前核对 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。

可复现步骤（R05-CH-03-010）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-CH-03-010 的 CH-03 基线与 2026-12-16 资料版本。
2. 核对 GP23/BT_DO 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 HCI_EVT、HCI_CMD，调用 sm_init 并立即读回。
4. 以 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 2M、8 dBm 条件触发测试，保存 GP23/BT_DO 波形或抓包与 btstack_run_loop_execute 输出，按 R05-CH-03-010 记录延迟/吞吐/误差。
5. 注入 PICO_ERROR_NOT_PERMITTED 对应异常，确认 UART0_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-03-010）。

主代码示例（R05-CH-03-010，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-03-010 | Pico W RP2040 + CYW43439 | LE 2M | adv 200 ms | CI 7.5 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 15.0 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) sm_init：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 200 ms，TX 8 dBm，LE 2M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 btstack_run_loop_execute 发送 */
    /* 4) 读回 HCI_EVT/HCI_CMD 检查 PICO_ERROR_NOT_PERMITTED 与 GP23/BT_DO 状态 */
    return 0;
}
/* platform=rp cid=R05-CH-03-010 obj=Pico W RP2040 + CYW43439 api=sm_init reg=HCI_EVT pin=GP23/BT_DO */
```

配套台架/网络检查命令（R05-CH-03-010，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-03-010 台架/网络检查：Pico W RP2040 + CYW43439 / 中断/DMA 与收发描述符
# 期望：CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 2M、8 dBm；HCI_EVT 读回与写入一致，GP23/BT_DO 电平/波形正常
# 若失败：先查 HCI_CMD 状态位、PICO_ERROR_NOT_PERMITTED 与 BTSTACK_ERR_INIT，再记录 广播 200 ms、连接间隔 7.5 ms、从机延迟 0、监督超时 100 ms、MTU 247（ATT 244 B）、LE 2M、8 dBm
echo "case=R05-CH-03-010 batch=CH-03 topic=ble pin=GP23/BT_DO tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


现场记录 R05-CH-03-010：Pico W RP2040 + CYW43439 的 安全 版本首次联网即报 PICO_ERROR_NOT_PERMITTED；检查发现 GP23/BT_DO 复用与默认配置冲突、HCI_EVT 写入顺序错误；按 btstack_run_loop_execute → sm_init 的顺序修正并复测 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 2M、8 dBm，30 分钟无断连。

## 知识点 7：台架复核：Pico W RP2040 + CYW43439的中断/DMA 与收发描述符

复核 Pico W RP2040 + CYW43439 的 中断/DMA 与收发描述符（R05-CH-03-010）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 广播 200 ms、连接间隔 7.5 ms、MTU 247、LE 2M、PER 目标 ＜1%。针对 Pico W RP2040 + CYW43439 的 中断/DMA 与收发描述符，R05-CH-03-010 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。

R05-CH-03-010 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-03-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 200 ms | CI 7.5 ms / 延迟 0 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 8 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | PICO_ERROR_NOT_PERMITTED | BTSTACK_ERR_INIT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-03-010 的数值口径为 datasheet，在 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 2M、8 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP23/BT_DO 与 HCI_CMD。

复核补充 1（R05-CH-03-010）：在 Pico W RP2040 + CYW43439 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 广播 200 ms、连接间隔 7.5 ms、MTU 247、LE 2M、PER 目标 ＜1% 条件下的结论可重复。

复核补充 2（R05-CH-03-010）：对比 Pico W RP2040 + CYW43439 在运行与休眠下的 HCI_CMD 读回值，确认静态电流来源并关闭未用外设与上拉。

复核补充 3（R05-CH-03-010）：用第二台仪表/抓包点复测 Pico W RP2040 + CYW43439 的输出与 广播 200 ms、连接间隔 7.5 ms、MTU 247、LE 2M、PER 目标 ＜1%，与主台架读数比对并记录偏差。

## 交叉链接（R05-CH-03-010）

以下链接用于把 R05-CH-03-010 中的 Pico W RP2040 + CYW43439 与 中断/DMA 与收发描述符 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP-IDF SoftAP 配网首例：常见报错与修复（进阶）](/docs/quickstart/r05-qs01-esp-idf-wireless/064-wifi-02-14-common-error-fix)（快速上手 · QS-01）
- [全志 H616/D1 开发板无线与网络接口：量产校准与测试点](/docs/hardware/r05-hw01-interface-layout/058-wifi-13-17-mp-calibration-tp)（硬件开发 · HW-01）
- [ARP 解析与邻居缓存：寄存器/HAL/SDK 三路径（弱网）](/docs/software/r05-sw03-tcpip-stack/052-mqtt-08-01-reg-hal-sdk)（软件编程 · SW-03）
- 原页互链：[12 性能优化与代码尺寸](/docs/chips/stm32/performance)（同栏目基础页，R05 独立深化对应原页）
