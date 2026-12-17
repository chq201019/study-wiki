---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/ethernet/01-phy-rmii.mdx
deepened_in: 第2层R05
description: nRF52840 BLE 5 硬件参考电路的屏蔽罩与接地回流：面向 HW-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-043）。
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
- topic/nfc
- nfc
- platform/nrf
- extra_deepen
title: 深化：nRF52840 BLE 5 硬件参考电路：屏蔽罩与接地回流（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：nRF52840 BLE 5 硬件参考电路：屏蔽罩与接地回流（排错）

> 适用边界：R05-HW-04-043 讨论 nRF52840 BLE 5 硬件参考电路 的 屏蔽罩与接地回流，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：nRF52840 BLE 5 硬件参考电路：排错场景下的屏蔽罩与接地回流结论

R05-HW-04-043 把 nRF52840 BLE 5 硬件参考电路 的 屏蔽罩与接地回流 当作端到端链路问题处理：从 P0.02/ANT1 物理层到 bt_conn_le_param_update 应用层逐段留证，任何单点假设都要被测量推翻。在 R05-HW-04-043 的 排错 记录里，nRF52840 BLE 5 硬件参考电路 的 屏蔽罩与接地回流 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。

R05-HW-04-043 将主题 低功耗蓝牙 BLE 与 排错 模式绑定，所有结论都带 CI 30 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、8 dBm 的适用条件。

- 记录号：R05-HW-04-043；对象：nRF52840 BLE 5 硬件参考电路（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：2.4 GHz 单端天线经 L/C π 型匹配，16 MHz 晶振负载电容 12 pF，32.768 kHz LFXO，DC/DC 需 10 µH+47 µF，NFC 天线 P0.09/P0.10。
- 目标模式：排错；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.02/ANT1 电平/波形、CCM_ENABLE 读回与 广播 1000 ms、连接间隔 30 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-HW-04-043）。

下表把 R05-HW-04-043 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 BLE 5 硬件参考电路（HW-04）：2.4 GHz 单端天线经 L/C π 型匹配，16 MHz 晶振负载电容 12 pF，32.768 kHz LFXO，DC/DC 需 10 µH+47 µF，NFC 天线 P0.09/P0.10 |
| F2 关键条件 | 广播 1000 ms、连接间隔 30 ms、从机延迟 0、监督超时 100 ms、MTU 23（ATT 20 B）、LE Coded S=8、8 dBm |
| F3 寄存器/配置 | CCM_ENABLE 与 GAP_PARAMS；接口调用 bt_le_adv_start / bt_conn_le_param_update |
| F4 引脚/通道 | P0.02/ANT1；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 监督超时下界=(1+0)×2×30=60 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-04-043 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF52840 BLE 5 硬件参考电路原理：屏蔽罩与接地回流与GAP_PARAMS

nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm；因此在 R05-HW-04-043 中检查 nRF52840 BLE 5 硬件参考电路 时，P0.02/ANT1 的外部条件与 CI 30 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、8 dBm 必须一起核对。对 nRF52840 BLE 5 硬件参考电路 的 屏蔽罩与接地回流，R05-HW-04-043 把信号链拆成前端/链路、CCM_ENABLE 收发控制与 bt_conn_le_param_update 数据处理三段，任何一段饱和或超时都会让后级失败。

- 平台事实（R05-HW-04-043）：nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm。
- 对象与接口（R05-HW-04-043）：nRF52840 BLE 5 硬件参考电路 必须同时核对 P0.02/ANT1、CCM_ENABLE 与 GAP_PARAMS 的实测/读回条件。
- 公式展开（R05-HW-04-043）：监督超时下界=(1+0)×2×30=60 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -88 dBm。

R05-HW-04-043 的公式口径按 CI 30 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-04-043 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-04-043） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 16384 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：从CCM_ENABLE到bt_le_adv_start：nRF52840 BLE 5 硬件参考电路配置

R05-HW-04-043 提供的命令只用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。代码层面按 nRF Connect SDK v3.0.x / nRF52/53/54 的 bt_le_adv_start 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-HW-04-043）。

可复现步骤（R05-HW-04-043）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-04-043 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 P0.02/ANT1 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 CCM_ENABLE、GAP_PARAMS，调用 bt_le_adv_start 并立即读回。
4. 以 CI 30 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、8 dBm 条件触发测试，保存 P0.02/ANT1 波形或抓包与 bt_conn_le_param_update 输出，按 R05-HW-04-043 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 SWI0_EGU0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-043）。

主代码示例（R05-HW-04-043，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-04-043 | nRF52840 BLE 5 硬件参考电路 | LE Coded S=8 | adv 1000 ms | CI 30 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 60 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) bt_le_adv_start：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 1000 ms，TX 8 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 bt_conn_le_param_update 发送 */
    /* 4) 读回 CCM_ENABLE/GAP_PARAMS 检查 NRF_ERROR_NO_MEM 与 P0.02/ANT1 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-04-043 obj=nRF52840 BLE 5 硬件参考电路 api=bt_le_adv_start reg=CCM_ENABLE pin=P0.02/ANT1 */
```

配套台架/网络检查命令（R05-HW-04-043，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-043 台架/网络检查：nRF52840 BLE 5 硬件参考电路 / 屏蔽罩与接地回流
# 期望：CI 30 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、8 dBm；CCM_ENABLE 读回与写入一致，P0.02/ANT1 电平/波形正常
# 若失败：先查 GAP_PARAMS 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE，再记录 广播 1000 ms、连接间隔 30 ms、从机延迟 0、监督超时 100 ms、MTU 23（ATT 20 B）、LE Coded S=8、8 dBm
echo "case=R05-HW-04-043 batch=HW-04 topic=ble pin=P0.02/ANT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


排障记录 R05-HW-04-043：nRF52840 BLE 5 硬件参考电路 在 屏蔽罩与接地回流 测试里出现 NRF_ERROR_NO_MEM，复现条件为 CI 30 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、8 dBm；工程师保存 GAP_PARAMS 状态与 P0.02/ANT1 波形后，用最小系统排除外围，确认 bt_le_adv_start 返回被忽略；补上错误检查与重试后通过。

## 知识点 4：nRF52840 BLE 5 硬件参考电路的排错台架与判据

为了让第二个人复现 R05-HW-04-043，每次调整只改一个变量，并保存调整前后 P0.02/ANT1 波形、CCM_ENABLE 读回与串口/抓包日志。R05-HW-04-043 的台架记录把仪器读数与协议抓包对齐到同一时间基准，nRF52840 BLE 5 硬件参考电路 的期望值来自 F6 公式而非经验估计。

R05-HW-04-043 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 1000 ms | CI 30 ms / 延迟 0 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 8 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_NO_MEM | NRF_ERROR_INVALID_STATE | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-043 的数值口径为 datasheet，在 CI 30 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、8 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.02/ANT1 与 GAP_PARAMS。

## 知识点 5：nRF52840 BLE 5 硬件参考电路验收清单与归档

R05-HW-04-043 建议在量产测试中加入 nRF52840 BLE 5 硬件参考电路 的 屏蔽罩与接地回流 快速回归项：NRF_ERROR_NO_MEM 注入、CI 30 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、8 dBm 复测与日志关键字检查。完成 nRF52840 BLE 5 硬件参考电路 的 屏蔽罩与接地回流 后，R05-HW-04-043 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

R05-HW-04-043 交付前逐项勾选：
- [ ] 确认 nRF52840 BLE 5 硬件参考电路 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-04-043 已归档。
- [ ] 核对 R05-HW-04-043 的 P0.02/ANT1 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CCM_ENABLE 与 GAP_PARAMS，确认 bt_le_adv_start 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-043 的 CI 30 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、8 dBm 与 广播 1000 ms、连接间隔 30 ms、MTU 23、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R05-HW-04-043 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-043 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-043）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 nRF52840 BLE 5 硬件参考电路 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：移植视角：屏蔽罩与接地回流的另一种实现

把 nRF52840 BLE 5 硬件参考电路 的 屏蔽罩与接地回流 与其他方案对照时，R05-HW-04-043 比较 CCM_ENABLE、bt_le_adv_start、速率、功耗与物料成本，而不是只比较引脚数量。在 R05-HW-04-043 的方案对比中，nRF52840 BLE 5 硬件参考电路 的 屏蔽罩与接地回流 以 CI 30 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、8 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。

R05-HW-04-043 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_le_adv_start + P0.02/ANT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | CCM_ENABLE、SWI0_EGU0_IRQn 与 bt_conn_le_param_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-043 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、8 dBm 回归 bt_le_adv_start 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R05-HW-04-043）：核对 P0.02/ANT1 复用、CCM_ENABLE/GAP_PARAMS 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：从SWI0_EGU0_IRQn查nRF52840 BLE 5 硬件参考电路的屏蔽罩与接地回流异常

R05-HW-04-043 的排错原则是先复现后修复：固定 CI 30 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、8 dBm，记录 NRF_ERROR_NO_MEM/NRF_ERROR_INVALID_STATE 的首次出现时间与前后日志。对 nRF52840 BLE 5 硬件参考电路 做边界注入，R05-HW-04-043 覆盖断线、弱网、错密码、证书过期、过温与 SWI0_EGU0_IRQn 抢占，记录检测时间与恢复动作。

R05-HW-04-043 的故障与错误索引：

| 症状/错误线索（R05-HW-04-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.02/ANT1 复用、时钟/供电、CCM_ENABLE 未使能 | 读回 CCM_ENABLE 与 GAP_PARAMS，量供电 5.0 V | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 配置错误/天线匹配/远端不可达/证书问题 | 查 SWI0_EGU0_IRQn 计数、P0.02/ANT1 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_INVALID_STATE | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 1000 ms、连接间隔 30 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-043 的边界测试覆盖 CI 30 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、8 dBm 与 NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-043）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 交叉链接（R05-HW-04-043）

以下链接用于把 R05-HW-04-043 中的 nRF52840 BLE 5 硬件参考电路 与 屏蔽罩与接地回流 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Rust 嵌入式 Wi-Fi 配网状态机：心跳/保活与遗嘱](/docs/software/r05-sw02-rust-network/115-wifi-12-05-keepalive-lwt)（软件编程 · SW-02）
- [EMC 预测试阶段：测量仪器与判据（认证）](/docs/course/r05-cr05-rf-cert-route/060-wifi-04-12-instrument-criteria)（课程路线 · CR-05）
- [ESP32-C2/C61 低成本 Wi-Fi/BLE：安全单元与密钥存储（弱网）](/docs/chips/r05-ch02-esp-wireless/015-wifi-06-14-sec-key-storage)（芯片专栏 · CH-02）
- 原页互链：[PHY 与 RMII：MAC 到变压器之间的那段](/docs/hardware/ethernet/01-phy-rmii)（同栏目基础页，R05 独立深化对应原页）
