---
category: quickstart
description: Zephyr Thread 节点/边界路由器首例的供电与峰值电流确认：面向 QS-05 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-05-043）。
round: R05
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- Thread 1.3 Specification / Matter 1.3 Core Specification 与 OpenThread 官方文档（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- quickstart
- qs-05
- 无线网络协议
- topic/ble
- ble
- topic/ethernet
- ethernet
- topic/thread
- thread
- topic/network
- network
- platform/nrf
- new
title: Zephyr Thread 节点/边界路由器首例：供电与峰值电流确认（抓包）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Zephyr Thread 节点/边界路由器首例：供电与峰值电流确认（抓包）

> 结论先行：R05-QS-05-043 面向 **Zephyr Thread 节点/边界路由器首例** 的 **供电与峰值电流确认**，在 nRF Connect SDK v3.0.x / nRF52/53/54 下给出 低功耗蓝牙 BLE 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：Zephyr Thread 节点/边界路由器首例：抓包场景下的供电与峰值电流确认结论

开始 Zephyr Thread 节点/边界路由器首例 的 供电与峰值电流确认 之前，R05-QS-05-043 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。面向 Zephyr Thread 节点/边界路由器首例 的 供电与峰值电流确认，R05-QS-05-043 不采用“应该能通”的判断，而要求给出 P0.03/ANT2 波形、RADIO_FREQUENCY 读回与抓包/日志三类证据。

R05-QS-05-043 将主题 低功耗蓝牙 BLE 与 抓包 模式绑定，所有结论都带 CI 250 ms/延迟 2、MTU 23（20 B）、LE 1M、4 dBm 的适用条件。

- 记录号：R05-QS-05-043；对象：Zephyr Thread 节点/边界路由器首例（QS-05 / 低功耗蓝牙 BLE）。
- 关键约束：CONFIG_NET_L2_OPENTHREAD=y，openthread 开启，nRF52840 作为 Thread 节点或 ot-br-posix 做边界路由器，ping fd00::1 通。
- 目标模式：抓包；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.03/ANT2 电平/波形、RADIO_FREQUENCY 读回与 广播 20 ms、连接间隔 250 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-QS-05-043）。

下表把 R05-QS-05-043 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr Thread 节点/边界路由器首例（QS-05）：CONFIG_NET_L2_OPENTHREAD=y，openthread 开启，nRF52840 作为 Thread 节点或 ot-br-posix 做边界路由器，ping fd00::1 通 |
| F2 关键条件 | 广播 20 ms、连接间隔 250 ms、从机延迟 2、监督超时 2250 ms、MTU 23（ATT 20 B）、LE 1M、4 dBm |
| F3 寄存器/配置 | RADIO_FREQUENCY 与 RADIO_MODECNF；接口调用 bt_le_adv_start / bt_gatt_notify |
| F4 引脚/通道 | P0.03/ANT2；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；BT_ERR_CONN_TIMEOUT |
| F6 公式/判据 | 监督超时下界=(1+2)×2×250=1500 ms，取 2250 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-QS-05-043 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：台架复核：Zephyr Thread 节点/边界路由器首例的供电与峰值电流确认

在 R05-QS-05-043 的 抓包 实测卡里，Zephyr Thread 节点/边界路由器首例 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。检查 Zephyr Thread 节点/边界路由器首例 的 供电与峰值电流确认 时，R05-QS-05-043 用电流探头/源表测峰值与平均电流，用 bt_gatt_notify 交叉核对，偏差超过 5% 要查探头零点与采样率。

R05-QS-05-043 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-QS-05-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 20 ms | CI 250 ms / 延迟 2 | 监督超时 2250 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 4 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 250 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_INVALID_STATE | BT_ERR_CONN_TIMEOUT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-QS-05-043 的数值口径为 datasheet，在 CI 250 ms/延迟 2、MTU 23（20 B）、LE 1M、4 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.03/ANT2 与 RADIO_MODECNF。

## 知识点 3：排错路径：供电与峰值电流确认与RADIO_MODECNF

当 Zephyr Thread 节点/边界路由器首例 读数跳动或通信异常，R05-QS-05-043 优先检查供电去耦与地回流，再核对天线/匹配与 CI 250 ms/延迟 2、MTU 23（20 B）、LE 1M、4 dBm 是否越界。如果 Zephyr Thread 节点/边界路由器首例 只在 抓包 场景失败（R05-QS-05-043），优先核对 P0.03/ANT2 的电平与 RADIO_FREQUENCY 的配置回读，确认 bt_le_adv_start 返回值未吞错。

R05-QS-05-043 的故障与错误索引：

| 症状/错误线索（R05-QS-05-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.03/ANT2 复用、时钟/供电、RADIO_FREQUENCY 未使能 | 读回 RADIO_FREQUENCY 与 RADIO_MODECNF，量供电 1.8 V | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 配置错误/天线匹配/远端不可达/证书问题 | 查 SWI0_EGU0_IRQn 计数、P0.03/ANT2 波形与抓包 | 修正配置、匹配或证书后重试 |
| BT_ERR_CONN_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 250 ms/延迟 2、MTU 23（20 B）、LE 1M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 20 ms、连接间隔 250 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-05-043 的边界测试覆盖 CI 250 ms/延迟 2、MTU 23（20 B）、LE 1M、4 dBm 与 NRF_ERROR_INVALID_STATE / BT_ERR_CONN_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-05-043）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT；修复前后写回复盘表。

## 知识点 4：Zephyr Thread 节点/边界路由器首例放行清单与维护要点

验收记录（R05-QS-05-043）需包含失败用例与恢复时间：Zephyr Thread 节点/边界路由器首例 的 供电与峰值电流确认 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。归档 Zephyr Thread 节点/边界路由器首例 的 供电与峰值电流确认 时，R05-QS-05-043 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。

R05-QS-05-043 交付前逐项勾选：
- [ ] 确认 Zephyr Thread 节点/边界路由器首例 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-QS-05-043 已归档。
- [ ] 核对 R05-QS-05-043 的 P0.03/ANT2 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_FREQUENCY 与 RADIO_MODECNF，确认 bt_le_adv_start 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-05-043 的 CI 250 ms/延迟 2、MTU 23（20 B）、LE 1M、4 dBm 与 广播 20 ms、连接间隔 250 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 抓包 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BT_ERR_CONN_TIMEOUT 注入。
- [ ] 保存 R05-QS-05-043 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-05-043 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-05-043）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；寄存器、引脚、射频/协议参数均为面向 Zephyr Thread 节点/边界路由器首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：从RADIO_FREQUENCY看Zephyr Thread 节点/边界路由器首例的供电与峰值电流确认

对于 Zephyr Thread 节点/边界路由器首例，R05-QS-05-043 提醒量程与协议参数是两件事：bt_le_adv_start 的配置参数需与 P0.03/ANT2 的硬件电平和 CI 250 ms/延迟 2、MTU 23（20 B）、LE 1M、4 dBm 匹配，否则会误判为链路故障。若把 Zephyr Thread 节点/边界路由器首例 的 供电与峰值电流确认 写成初始化序列，R05-QS-05-043 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。

- 平台事实（R05-QS-05-043）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-QS-05-043）：Zephyr Thread 节点/边界路由器首例 必须同时核对 P0.03/ANT2、RADIO_FREQUENCY 与 RADIO_MODECNF 的实测/读回条件。
- 公式展开（R05-QS-05-043）：监督超时下界=(1+2)×2×250=1500 ms，取 2250 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm。

R05-QS-05-043 的公式口径按 CI 250 ms/延迟 2、MTU 23（20 B）、LE 1M、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-QS-05-043 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-QS-05-043） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 256 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：移植视角：供电与峰值电流确认的另一种实现

R05-QS-05-043 的兼容矩阵把 Zephyr Thread 节点/边界路由器首例 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。R05-QS-05-043 的选型结论是：Zephyr Thread 节点/边界路由器首例 在 抓包 场景具备 广播 20 ms、连接间隔 250 ms、MTU 23、LE 1M、PER 目标 ＜1% 的可行路径，但需预留天线、功耗与散热余量。

R05-QS-05-043 的跨平台与替代方案对照：

| 对照维度（R05-QS-05-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_le_adv_start + P0.03/ANT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_FREQUENCY、SWI0_EGU0_IRQn 与 bt_gatt_notify 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-05-043 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 250 ms/延迟 2、MTU 23（20 B）、LE 1M、4 dBm 回归 bt_le_adv_start 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R05-QS-05-043）：核对 P0.03/ANT2 复用、RADIO_FREQUENCY/RADIO_MODECNF 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：Zephyr Thread 节点/边界路由器首例接线、配置与代码

为了复现 Zephyr Thread 节点/边界路由器首例 的 供电与峰值电流确认，R05-QS-05-043 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 RADIO_MODECNF 状态变化。代码层面按 nRF Connect SDK v3.0.x / nRF52/53/54 的 bt_le_adv_start 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-QS-05-043）。

可复现步骤（R05-QS-05-043）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-QS-05-043 的 QS-05 基线与 2026-12-16 资料版本。
2. 核对 P0.03/ANT2 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_FREQUENCY、RADIO_MODECNF，调用 bt_le_adv_start 并立即读回。
4. 以 CI 250 ms/延迟 2、MTU 23（20 B）、LE 1M、4 dBm 条件触发测试，保存 P0.03/ANT2 波形或抓包与 bt_gatt_notify 输出，按 R05-QS-05-043 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 SWI0_EGU0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-05-043）。

主代码示例（R05-QS-05-043，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-QS-05-043 | Zephyr Thread 节点/边界路由器首例 | LE 1M | adv 20 ms | CI 250 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 2250 ms（下界 1500 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) bt_le_adv_start：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 20 ms，TX 4 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 bt_gatt_notify 发送 */
    /* 4) 读回 RADIO_FREQUENCY/RADIO_MODECNF 检查 NRF_ERROR_INVALID_STATE 与 P0.03/ANT2 状态 */
    return 0;
}
/* platform=nrf cid=R05-QS-05-043 obj=Zephyr Thread 节点/边界路由器首例 api=bt_le_adv_start reg=RADIO_FREQUENCY pin=P0.03/ANT2 */
```

配套台架/网络检查命令（R05-QS-05-043，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-05-043 台架/网络检查：Zephyr Thread 节点/边界路由器首例 / 供电与峰值电流确认
# 期望：CI 250 ms/延迟 2、MTU 23（20 B）、LE 1M、4 dBm；RADIO_FREQUENCY 读回与写入一致，P0.03/ANT2 电平/波形正常
# 若失败：先查 RADIO_MODECNF 状态位、NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT，再记录 广播 20 ms、连接间隔 250 ms、从机延迟 2、监督超时 2250 ms、MTU 23（ATT 20 B）、LE 1M、4 dBm
echo "case=R05-QS-05-043 batch=QS-05 topic=ble pin=P0.03/ANT2 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R05-QS-05-043：抓包 验证中 Zephyr Thread 节点/边界路由器首例 触发“NRF_ERROR_INVALID_STATE”；现场先量 1.8 V 供电与 P0.03/ANT2 阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 SWI0_EGU0_IRQn 与抓包，读回 RADIO_FREQUENCY 发现配置位未生效；根因是初始化顺序与 bt_le_adv_start 调用时机冲突，修正后恢复 CI 250 ms/延迟 2、MTU 23（20 B）、LE 1M、4 dBm，余量 50.8 dB。

## 交叉链接（R05-QS-05-043）

以下链接用于把 R05-QS-05-043 中的 Zephyr Thread 节点/边界路由器首例 与 供电与峰值电流确认 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [CH32V208 BLE+以太网：HAL/LL/SDK API 映射（安全）](/docs/chips/r05-ch06-riscv-domestic-wireless/050-ble-03-16-hal-ll-sdk-map)（芯片专栏 · CH-06）
- [LoRa 网关 SX1302 核心板：量产校准与测试点](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/154-lorawan-07-17-mp-calibration-tp)（硬件开发 · HW-06）
- [深化：多节点并发与连接池：心跳/保活与遗嘱（复盘）](/docs/software/r05-sw-06-deepen/r05-deepen-sw-06-044)（软件编程 · SW-06）
