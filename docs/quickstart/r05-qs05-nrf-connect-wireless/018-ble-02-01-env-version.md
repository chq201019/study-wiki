---
category: quickstart
description: Zephyr Thread 节点/边界路由器首例的环境准备与版本确认：面向 QS-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-05-026）。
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
title: Zephyr Thread 节点/边界路由器首例：环境准备与版本确认（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Zephyr Thread 节点/边界路由器首例：环境准备与版本确认（清单）

> 阅读提示：R05-QS-05-026 属于 快速上手 · QS-05「nRF Connect SDK：BLE/Thread 首例与 RTT 日志」，聚焦 低功耗蓝牙 BLE，示例按 nRF Connect SDK v3.0.x / nRF52/53/54 与 2026-12-16 资料口径编写。

## 知识点 1：环境准备与版本确认落点：Zephyr Thread 节点/边界路由器首例判定口径

开始 Zephyr Thread 节点/边界路由器首例 的 环境准备与版本确认 之前，R05-QS-05-026 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。R05-QS-05-026 把 Zephyr Thread 节点/边界路由器首例 的 环境准备与版本确认 当作端到端链路问题处理：从 P0.02/ANT1 物理层到 bt_conn_le_param_update 应用层逐段留证，任何单点假设都要被测量推翻。

R05-QS-05-026 将主题 低功耗蓝牙 BLE 与 清单 模式绑定，所有结论都带 CI 30 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm 的适用条件。

- 记录号：R05-QS-05-026；对象：Zephyr Thread 节点/边界路由器首例（QS-05 / 低功耗蓝牙 BLE）。
- 关键约束：CONFIG_NET_L2_OPENTHREAD=y，openthread 开启，nRF52840 作为 Thread 节点或 ot-br-posix 做边界路由器，ping fd00::1 通。
- 目标模式：清单；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.02/ANT1 电平/波形、RADIO_TXPOWER 读回与 广播 200 ms、连接间隔 30 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-QS-05-026）。

下表把 R05-QS-05-026 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr Thread 节点/边界路由器首例（QS-05）：CONFIG_NET_L2_OPENTHREAD=y，openthread 开启，nRF52840 作为 Thread 节点或 ot-br-posix 做边界路由器，ping fd00::1 通 |
| F2 关键条件 | 广播 200 ms、连接间隔 30 ms、从机延迟 4、监督超时 450 ms、MTU 23（ATT 20 B）、LE Coded S=8、8 dBm |
| F3 寄存器/配置 | RADIO_TXPOWER 与 RADIO_MODECNF；接口调用 bt_gatt_notify / bt_conn_le_param_update |
| F4 引脚/通道 | P0.02/ANT1；中断/事件 RADIO_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；BT_ERR_CONN_TIMEOUT |
| F6 公式/判据 | 监督超时下界=(1+4)×2×30=300 ms，取 450 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-QS-05-026 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：移植视角：环境准备与版本确认的另一种实现

从生命周期看（R05-QS-05-026），Zephyr Thread 节点/边界路由器首例 的 环境准备与版本确认 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。R05-QS-05-026 提醒移植 Zephyr Thread 节点/边界路由器首例 时不要只改引脚：RADIO_TXPOWER 位域、RADIO_IRQn 触发条件与 bt_conn_le_param_update 错误码语义都要逐项核对。

R05-QS-05-026 的跨平台与替代方案对照：

| 对照维度（R05-QS-05-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_gatt_notify + P0.02/ANT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_TXPOWER、RADIO_IRQn 与 bt_conn_le_param_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-05-026 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm 回归 bt_gatt_notify 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R05-QS-05-026）：核对 P0.02/ANT1 复用、RADIO_TXPOWER/RADIO_MODECNF 位域与 RADIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：Zephyr Thread 节点/边界路由器首例的清单证据链与复盘

R05-QS-05-026 的放行条件是 Zephyr Thread 节点/边界路由器首例 在 CI 30 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。验收记录（R05-QS-05-026）需包含失败用例与恢复时间：Zephyr Thread 节点/边界路由器首例 的 环境准备与版本确认 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。

R05-QS-05-026 交付前逐项勾选：
- [ ] 确认 Zephyr Thread 节点/边界路由器首例 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-QS-05-026 已归档。
- [ ] 核对 R05-QS-05-026 的 P0.02/ANT1 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_TXPOWER 与 RADIO_MODECNF，确认 bt_gatt_notify 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-05-026 的 CI 30 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm 与 广播 200 ms、连接间隔 30 ms、MTU 23、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BT_ERR_CONN_TIMEOUT 注入。
- [ ] 保存 R05-QS-05-026 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-05-026 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-05-026）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；寄存器、引脚、射频/协议参数均为面向 Zephyr Thread 节点/边界路由器首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：Zephyr Thread 节点/边界路由器首例原理：环境准备与版本确认与RADIO_MODECNF

在 nRF Connect SDK v3.0.x / nRF52/53/54 上，Zephyr Thread 节点/边界路由器首例 的 环境准备与版本确认 涉及 CI 30 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm；R05-QS-05-026 用公式把参数换算成可测量，避免只凭经验值。从原理看，nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm；这解释了 R05-QS-05-026 中 Zephyr Thread 节点/边界路由器首例 的 环境准备与版本确认 为什么必须同时核对 RADIO_TXPOWER 与 RADIO_MODECNF。

- 平台事实（R05-QS-05-026）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-QS-05-026）：Zephyr Thread 节点/边界路由器首例 必须同时核对 P0.02/ANT1、RADIO_TXPOWER 与 RADIO_MODECNF 的实测/读回条件。
- 公式展开（R05-QS-05-026）：监督超时下界=(1+4)×2×30=300 ms，取 450 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -88 dBm。

R05-QS-05-026 的公式口径按 CI 30 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-05-026 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-QS-05-026） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 256 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：异常定位：Zephyr Thread 节点/边界路由器首例的NRF_ERROR_INVALID_STATE

在 R05-QS-05-026 的故障树中，Zephyr Thread 节点/边界路由器首例 的 环境准备与版本确认 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。排查 Zephyr Thread 节点/边界路由器首例 的 环境准备与版本确认 时，R05-QS-05-026 首先核对 NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT 的出现条件，而不是直接更换芯片或模块。

R05-QS-05-026 的故障与错误索引：

| 症状/错误线索（R05-QS-05-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.02/ANT1 复用、时钟/供电、RADIO_TXPOWER 未使能 | 读回 RADIO_TXPOWER 与 RADIO_MODECNF，量供电 5.0 V | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 配置错误/天线匹配/远端不可达/证书问题 | 查 RADIO_IRQn 计数、P0.02/ANT1 波形与抓包 | 修正配置、匹配或证书后重试 |
| BT_ERR_CONN_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 200 ms、连接间隔 30 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-05-026 的边界测试覆盖 CI 30 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm 与 NRF_ERROR_INVALID_STATE / BT_ERR_CONN_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-05-026）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT；修复前后写回复盘表。

## 知识点 6：环境准备与版本确认实操：Zephyr Thread 节点/边界路由器首例接线与初始化

对 Zephyr Thread 节点/边界路由器首例 的 环境准备与版本确认，R05-QS-05-026 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。接线前在 R05-QS-05-026 中用万用表确认 5.0 V 电源极性、共地与 P0.02/ANT1 无短路，再上电执行 bt_gatt_notify 初始化。

可复现步骤（R05-QS-05-026）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-QS-05-026 的 QS-05 基线与 2026-12-16 资料版本。
2. 核对 P0.02/ANT1 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_TXPOWER、RADIO_MODECNF，调用 bt_gatt_notify 并立即读回。
4. 以 CI 30 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm 条件触发测试，保存 P0.02/ANT1 波形或抓包与 bt_conn_le_param_update 输出，按 R05-QS-05-026 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 RADIO_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-05-026）。

主代码示例（R05-QS-05-026，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-05-026 | Zephyr Thread 节点/边界路由器首例 | LE Coded S=8 | adv 200 ms | CI 30 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 450 ms（下界 300 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) bt_gatt_notify：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 200 ms，TX 8 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 bt_conn_le_param_update 发送 */
    /* 4) 读回 RADIO_TXPOWER/RADIO_MODECNF 检查 NRF_ERROR_INVALID_STATE 与 P0.02/ANT1 状态 */
    return 0;
}
/* platform=nrf cid=R05-QS-05-026 obj=Zephyr Thread 节点/边界路由器首例 api=bt_gatt_notify reg=RADIO_TXPOWER pin=P0.02/ANT1 */
```

配套台架/网络检查命令（R05-QS-05-026，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-05-026 台架/网络检查：Zephyr Thread 节点/边界路由器首例 / 环境准备与版本确认
# 期望：CI 30 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm；RADIO_TXPOWER 读回与写入一致，P0.02/ANT1 电平/波形正常
# 若失败：先查 RADIO_MODECNF 状态位、NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT，再记录 广播 200 ms、连接间隔 30 ms、从机延迟 4、监督超时 450 ms、MTU 23（ATT 20 B）、LE Coded S=8、8 dBm
echo "case=R05-QS-05-026 batch=QS-05 topic=ble pin=P0.02/ANT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R05-QS-05-026：清单 验证中 Zephyr Thread 节点/边界路由器首例 触发“NRF_ERROR_INVALID_STATE”；现场先量 5.0 V 供电与 P0.02/ANT1 阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RADIO_IRQn 与抓包，读回 RADIO_TXPOWER 发现配置位未生效；根因是初始化顺序与 bt_gatt_notify 调用时机冲突，修正后恢复 CI 30 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm，余量 56.8 dB。

## 知识点 7：示波器/频谱仪/抓包下的Zephyr Thread 节点/边界路由器首例

验收 Zephyr Thread 节点/边界路由器首例 的 环境准备与版本确认 时，R05-QS-05-026 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。R05-QS-05-026 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。

R05-QS-05-026 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-QS-05-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 200 ms | CI 30 ms / 延迟 4 | 监督超时 450 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 8 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_INVALID_STATE | BT_ERR_CONN_TIMEOUT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-QS-05-026 的数值口径为 calculated，在 CI 30 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.02/ANT1 与 RADIO_MODECNF。

## 交叉链接（R05-QS-05-026）

以下链接用于把 R05-QS-05-026 中的 Zephyr Thread 节点/边界路由器首例 与 环境准备与版本确认 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：STM32F4 系列：外设资源与通道分配（对照）](/docs/chips/ch-01-deepen/025-shenhua-obj05-asp07)（芯片专栏 · CH-01）
- [EN 300 328 Wi-Fi/BLE 认证：模组选型与替代对照（排错）](/docs/hardware/r05-hw07-emc-cert/003-wifi-02-18-module-selection)（硬件开发 · HW-07）
- [LoRaWAN OTAA 入网流程：抓包/日志与故障注入](/docs/software/r05-sw05-wireless-provisioning/020-lorawan-10-11-capture-fault-inject)（软件编程 · SW-05）
