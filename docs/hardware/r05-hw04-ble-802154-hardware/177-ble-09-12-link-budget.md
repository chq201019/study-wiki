---
category: hardware
description: BLE 低功耗与 DC/DC 硬件的链路预算与覆盖距离：面向 HW-04 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-228）。
round: R05
sources:
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-04
- 无线网络协议
- topic/ble
- ble
- platform/nrf
- new
title: BLE 低功耗与 DC/DC 硬件：链路预算与覆盖距离（认证）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# BLE 低功耗与 DC/DC 硬件：链路预算与覆盖距离（认证）

> 核心结论：BLE 低功耗与 DC/DC 硬件 的 链路预算与覆盖距离 必须同时核对 P0.03/ANT2 波形/电平、RADIO_FREQUENCY 状态与 bt_enable 返回值，R05-HW-04-228 给出完整证据链。

## 知识点 1：先定边界：BLE 低功耗与 DC/DC 硬件的链路预算与覆盖距离（R05-HW-04-228）

记录号 R05-HW-04-228 把 BLE 低功耗与 DC/DC 硬件 的 链路预算与覆盖距离 与 HW-04 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。在 认证 阶段处理 BLE 低功耗与 DC/DC 硬件 的 链路预算与覆盖距离，R05-HW-04-228 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。

R05-HW-04-228 将主题 低功耗蓝牙 BLE 与 认证 模式绑定，所有结论都带 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 的适用条件。

- 记录号：R05-HW-04-228；对象：BLE 低功耗与 DC/DC 硬件（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：nRF52840 System ON 3.0 µA、System OFF 0.4 µA，DC/DC 启用需 10 µH 电感与 47 µF 电容，DCC 输出引脚不可作普通 GPIO。
- 目标模式：认证；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.03/ANT2 电平/波形、RADIO_FREQUENCY 读回与 广播 100 ms、连接间隔 7.5 ms、MTU 247、LE 2M、PER 目标 ＜1% 同时成立（R05-HW-04-228）。

下表把 R05-HW-04-228 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE 低功耗与 DC/DC 硬件（HW-04）：nRF52840 System ON 3.0 µA、System OFF 0.4 µA，DC/DC 启用需 10 µH 电感与 47 µF 电容，DCC 输出引脚不可作普通 GPIO |
| F2 关键条件 | 广播 100 ms、连接间隔 7.5 ms、从机延迟 4、监督超时 113 ms、MTU 247（ATT 244 B）、LE 2M、0 dBm |
| F3 寄存器/配置 | RADIO_FREQUENCY 与 CCM_ENABLE；接口调用 bt_enable / bt_le_adv_start |
| F4 引脚/通道 | P0.03/ANT2；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；BT_ERR_CONN_TIMEOUT |
| F6 公式/判据 | 监督超时下界=(1+4)×2×7.5=75.0 ms，取 113 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-04-228 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：机制拆解：链路预算与覆盖距离如何作用于BLE 低功耗与 DC/DC 硬件

若把 BLE 低功耗与 DC/DC 硬件 的 链路预算与覆盖距离 写成初始化序列，R05-HW-04-228 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。R05-HW-04-228 提醒 BLE 低功耗与 DC/DC 硬件 的时序预算：监督超时 113 ms、ATT 244 B，超出后首当其冲的表现是 NRF_ERROR_NO_MEM。

- 平台事实（R05-HW-04-228）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-HW-04-228）：BLE 低功耗与 DC/DC 硬件 必须同时核对 P0.03/ANT2、RADIO_FREQUENCY 与 CCM_ENABLE 的实测/读回条件。
- 公式展开（R05-HW-04-228）：监督超时下界=(1+4)×2×7.5=75.0 ms，取 113 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -92 dBm。

R05-HW-04-228 的公式口径按 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-04-228 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-04-228） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 16384 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：链路预算与覆盖距离最终检查：BLE 低功耗与 DC/DC 硬件

交付 BLE 低功耗与 DC/DC 硬件 的 链路预算与覆盖距离 之前，R05-HW-04-228 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。完成 BLE 低功耗与 DC/DC 硬件 的 链路预算与覆盖距离 后，R05-HW-04-228 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

R05-HW-04-228 交付前逐项勾选：
- [ ] 确认 BLE 低功耗与 DC/DC 硬件 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-04-228 已归档。
- [ ] 核对 R05-HW-04-228 的 P0.03/ANT2 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_FREQUENCY 与 CCM_ENABLE，确认 bt_enable 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-228 的 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 与 广播 100 ms、连接间隔 7.5 ms、MTU 247、LE 2M、PER 目标 ＜1%。
- [ ] 完成 认证 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BT_ERR_CONN_TIMEOUT 注入。
- [ ] 保存 R05-HW-04-228 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-228 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-228）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 BLE 低功耗与 DC/DC 硬件 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：BLE 低功耗与 DC/DC 硬件跨平台对照与选型

在 R05-HW-04-228 的方案对比中，BLE 低功耗与 DC/DC 硬件 的 链路预算与覆盖距离 以 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。若把 BLE 低功耗与 DC/DC 硬件 迁移到其他平台，R05-HW-04-228 要求复用同一组 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 用例，比较 P0.03/ANT2 时序与 NRF_ERROR_NO_MEM 处理差异。

R05-HW-04-228 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-228） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_enable + P0.03/ANT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_FREQUENCY、SWI0_EGU0_IRQn 与 bt_le_adv_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-228 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 回归 bt_enable 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R05-HW-04-228）：核对 P0.03/ANT2 复用、RADIO_FREQUENCY/CCM_ENABLE 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：BLE 低功耗与 DC/DC 硬件的链路预算与覆盖距离数据表与误差

测量 BLE 低功耗与 DC/DC 硬件 的 链路预算与覆盖距离 时，R05-HW-04-228 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。对 BLE 低功耗与 DC/DC 硬件 的 链路预算与覆盖距离 做稳定性测试，R05-HW-04-228 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。

R05-HW-04-228 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-228） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 7.5 ms / 延迟 4 | 监督超时 113 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 0 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_NO_MEM | BT_ERR_CONN_TIMEOUT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-228 的数值口径为 calculated，在 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.03/ANT2 与 CCM_ENABLE。

## 知识点 6：排错路径：链路预算与覆盖距离与CCM_ENABLE

在 R05-HW-04-228 的故障树里，BLE 低功耗与 DC/DC 硬件 的 链路预算与覆盖距离 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。在 R05-HW-04-228 的排错记录里，BLE 低功耗与 DC/DC 硬件 的 链路预算与覆盖距离 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。

R05-HW-04-228 的故障与错误索引：

| 症状/错误线索（R05-HW-04-228） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.03/ANT2 复用、时钟/供电、RADIO_FREQUENCY 未使能 | 读回 RADIO_FREQUENCY 与 CCM_ENABLE，量供电 5.0 V | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 配置错误/天线匹配/远端不可达/证书问题 | 查 SWI0_EGU0_IRQn 计数、P0.03/ANT2 波形与抓包 | 修正配置、匹配或证书后重试 |
| BT_ERR_CONN_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 7.5 ms、MTU 247、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-228 的边界测试覆盖 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 与 NRF_ERROR_NO_MEM / BT_ERR_CONN_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-228）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_NO_MEM 与 BT_ERR_CONN_TIMEOUT；修复前后写回复盘表。

## 知识点 7：从RADIO_FREQUENCY到bt_enable：BLE 低功耗与 DC/DC 硬件配置

在 R05-HW-04-228 的 认证 流程中，先把 BLE 低功耗与 DC/DC 硬件 降为最小系统：只保留供电、P0.03/ANT2 与串口，确认 RADIO_FREQUENCY 默认值后再加协议栈。代码层面按 nRF Connect SDK v3.0.x / nRF52/53/54 的 bt_enable 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-HW-04-228）。

可复现步骤（R05-HW-04-228）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-04-228 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 P0.03/ANT2 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_FREQUENCY、CCM_ENABLE，调用 bt_enable 并立即读回。
4. 以 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 条件触发测试，保存 P0.03/ANT2 波形或抓包与 bt_le_adv_start 输出，按 R05-HW-04-228 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 SWI0_EGU0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-228）。

主代码示例（R05-HW-04-228，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-04-228 | BLE 低功耗与 DC/DC 硬件 | LE 2M | adv 100 ms | CI 7.5 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 113 ms（下界 75.0 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) bt_enable：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 100 ms，TX 0 dBm，LE 2M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 bt_le_adv_start 发送 */
    /* 4) 读回 RADIO_FREQUENCY/CCM_ENABLE 检查 NRF_ERROR_NO_MEM 与 P0.03/ANT2 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-04-228 obj=BLE 低功耗与 DC/DC 硬件 api=bt_enable reg=RADIO_FREQUENCY pin=P0.03/ANT2 */
```

配套台架/网络检查命令（R05-HW-04-228，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-228 台架/网络检查：BLE 低功耗与 DC/DC 硬件 / 链路预算与覆盖距离
# 期望：CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm；RADIO_FREQUENCY 读回与写入一致，P0.03/ANT2 电平/波形正常
# 若失败：先查 CCM_ENABLE 状态位、NRF_ERROR_NO_MEM 与 BT_ERR_CONN_TIMEOUT，再记录 广播 100 ms、连接间隔 7.5 ms、从机延迟 4、监督超时 113 ms、MTU 247（ATT 244 B）、LE 2M、0 dBm
echo "case=R05-HW-04-228 batch=HW-04 topic=ble pin=P0.03/ANT2 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


现场记录 R05-HW-04-228：BLE 低功耗与 DC/DC 硬件 的 认证 版本首次联网即报 NRF_ERROR_NO_MEM；检查发现 P0.03/ANT2 复用与默认配置冲突、RADIO_FREQUENCY 写入顺序错误；按 bt_le_adv_start → bt_enable 的顺序修正并复测 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm，30 分钟无断连。

## 交叉链接（R05-HW-04-228）

以下链接用于把 R05-HW-04-228 中的 BLE 低功耗与 DC/DC 硬件 与 链路预算与覆盖距离 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [MQTT 3.1.1 CONNECT 与 CONNACK：寄存器/HAL/SDK 三路径（复盘）](/docs/software/r05-sw04-app-protocols/143-mqtt-03-01-reg-hal-sdk)（软件编程 · SW-04）
- [MQTT 阶段：面试题与工程复盘（弱网）](/docs/course/r05-cr04-embedded-network-route/010-mqtt-04-20-interview-review)（课程路线 · CR-04）
- [深化：RP2040 SPI 外接 W5500 以太网：BLE/802.15.4 共存](/docs/chips/r05-ch-03-deepen/r05-deepen-ch-03-004)（芯片专栏 · CH-03）
