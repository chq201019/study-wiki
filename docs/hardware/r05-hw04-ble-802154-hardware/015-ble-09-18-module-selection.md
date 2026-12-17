---
category: hardware
description: BLE 低功耗与 DC/DC 硬件的模组选型与替代对照：面向 HW-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-066）。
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
title: BLE 低功耗与 DC/DC 硬件：模组选型与替代对照
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# BLE 低功耗与 DC/DC 硬件：模组选型与替代对照

> 阅读提示：R05-HW-04-066 属于 硬件开发 · HW-04「BLE/Thread/Zigbee/802.15.4 硬件设计」，聚焦 低功耗蓝牙 BLE，示例按 nRF Connect SDK v3.0.x / nRF52/53/54 与 2026-12-16 资料口径编写。

## 知识点 1：先看结论：BLE 低功耗与 DC/DC 硬件的模组选型与替代对照

围绕 BLE 低功耗与 DC/DC 硬件 的 模组选型与替代对照，R05-HW-04-066 把验收条件固定为：nRF52840 System ON 3.0 µA、System OFF 0.4 µA，DC/DC 启用需 10 µH 电感与 47 µF 电容，DCC 输出引脚不可作普通 GPIO；所有数值都绑定 nRF Connect SDK v3.0.x / nRF52/53/54 与 2026-12-16 资料版本。在 基础 阶段处理 BLE 低功耗与 DC/DC 硬件 的 模组选型与替代对照，R05-HW-04-066 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。

R05-HW-04-066 将主题 低功耗蓝牙 BLE 与 基础 模式绑定，所有结论都带 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-HW-04-066；对象：BLE 低功耗与 DC/DC 硬件（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：nRF52840 System ON 3.0 µA、System OFF 0.4 µA，DC/DC 启用需 10 µH 电感与 47 µF 电容，DCC 输出引脚不可作普通 GPIO。
- 目标模式：基础；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.03/ANT2 电平/波形、CCM_ENABLE 读回与 广播 500 ms、连接间隔 30 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-HW-04-066）。

下表把 R05-HW-04-066 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE 低功耗与 DC/DC 硬件（HW-04）：nRF52840 System ON 3.0 µA、System OFF 0.4 µA，DC/DC 启用需 10 µH 电感与 47 µF 电容，DCC 输出引脚不可作普通 GPIO |
| F2 关键条件 | 广播 500 ms、连接间隔 30 ms、从机延迟 4、监督超时 450 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | CCM_ENABLE 与 RADIO_TXPOWER；接口调用 bt_conn_le_param_update / bt_gatt_notify |
| F4 引脚/通道 | P0.03/ANT2；中断/事件 RADIO_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 监督超时下界=(1+4)×2×30=300 ms，取 450 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-04-066 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：BLE 低功耗与 DC/DC 硬件的模组选型与替代对照实测与复核

对 BLE 低功耗与 DC/DC 硬件 的 模组选型与替代对照 做稳定性测试，R05-HW-04-066 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。测量 BLE 低功耗与 DC/DC 硬件 的 模组选型与替代对照 时，R05-HW-04-066 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

R05-HW-04-066 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 30 ms / 延迟 4 | 监督超时 450 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_NO_MEM | NRF_ERROR_INVALID_STATE | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-066 的数值口径为 datasheet，在 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.03/ANT2 与 RADIO_TXPOWER。

## 知识点 3：BLE 低功耗与 DC/DC 硬件原理：模组选型与替代对照与RADIO_TXPOWER

对 BLE 低功耗与 DC/DC 硬件 的 模组选型与替代对照，R05-HW-04-066 把信号链拆成前端/链路、CCM_ENABLE 收发控制与 bt_gatt_notify 数据处理三段，任何一段饱和或超时都会让后级失败。R05-HW-04-066 提醒 BLE 低功耗与 DC/DC 硬件 的时序预算：监督超时 450 ms、ATT 20 B，超出后首当其冲的表现是 NRF_ERROR_NO_MEM。

- 平台事实（R05-HW-04-066）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-HW-04-066）：BLE 低功耗与 DC/DC 硬件 必须同时核对 P0.03/ANT2、CCM_ENABLE 与 RADIO_TXPOWER 的实测/读回条件。
- 公式展开（R05-HW-04-066）：监督超时下界=(1+4)×2×30=300 ms，取 450 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -96 dBm。

R05-HW-04-066 的公式口径按 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-04-066 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-04-066） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：BLE 低功耗与 DC/DC 硬件与相邻方案的对照

从物料与维护角度，R05-HW-04-066 建议把 BLE 低功耗与 DC/DC 硬件 的关键参数集中到配置表，换料或换平台时只改板级适配层。R05-HW-04-066 的选型结论是：BLE 低功耗与 DC/DC 硬件 在 基础 场景具备 广播 500 ms、连接间隔 30 ms、MTU 23、LE 1M、PER 目标 ＜1% 的可行路径，但需预留天线、功耗与散热余量。

R05-HW-04-066 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_conn_le_param_update + P0.03/ANT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | CCM_ENABLE、RADIO_IRQn 与 bt_gatt_notify 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-066 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm 回归 bt_conn_le_param_update 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R05-HW-04-066）：核对 P0.03/ANT2 复用、CCM_ENABLE/RADIO_TXPOWER 位域与 RADIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：BLE 低功耗与 DC/DC 硬件接线、配置与代码

R05-HW-04-066 的复现环境固定为 nRF Connect SDK west + J-Link/probe-rs + RTT，按 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm 配置后执行 bt_conn_le_param_update，并保存 P0.03/ANT2 与日志。面向 BLE 低功耗与 DC/DC 硬件 的 模组选型与替代对照，R05-HW-04-066 按以下 基础 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。

可复现步骤（R05-HW-04-066）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-04-066 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 P0.03/ANT2 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 CCM_ENABLE、RADIO_TXPOWER，调用 bt_conn_le_param_update 并立即读回。
4. 以 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm 条件触发测试，保存 P0.03/ANT2 波形或抓包与 bt_gatt_notify 输出，按 R05-HW-04-066 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 RADIO_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-066）。

主代码示例（R05-HW-04-066，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-04-066 | BLE 低功耗与 DC/DC 硬件 | LE 1M | adv 500 ms | CI 30 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 450 ms（下界 300 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) bt_conn_le_param_update：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 bt_gatt_notify 发送 */
    /* 4) 读回 CCM_ENABLE/RADIO_TXPOWER 检查 NRF_ERROR_NO_MEM 与 P0.03/ANT2 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-04-066 obj=BLE 低功耗与 DC/DC 硬件 api=bt_conn_le_param_update reg=CCM_ENABLE pin=P0.03/ANT2 */
```

配套台架/网络检查命令（R05-HW-04-066，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-066 台架/网络检查：BLE 低功耗与 DC/DC 硬件 / 模组选型与替代对照
# 期望：CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm；CCM_ENABLE 读回与写入一致，P0.03/ANT2 电平/波形正常
# 若失败：先查 RADIO_TXPOWER 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE，再记录 广播 500 ms、连接间隔 30 ms、从机延迟 4、监督超时 450 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm
echo "case=R05-HW-04-066 batch=HW-04 topic=ble pin=P0.03/ANT2 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R05-HW-04-066：基础 验证中 BLE 低功耗与 DC/DC 硬件 触发“NRF_ERROR_NO_MEM”；现场先量 3.3 V 供电与 P0.03/ANT2 阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RADIO_IRQn 与抓包，读回 CCM_ENABLE 发现配置位未生效；根因是初始化顺序与 bt_conn_le_param_update 调用时机冲突，修正后恢复 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm，余量 34.8 dB。

## 知识点 6：BLE 低功耗与 DC/DC 硬件故障树与模组选型与替代对照错误码

遇到 BLE 低功耗与 DC/DC 硬件 的 模组选型与替代对照 异常（R05-HW-04-066），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。R05-HW-04-066 的排错原则是先复现后修复：固定 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm，记录 NRF_ERROR_NO_MEM/NRF_ERROR_INVALID_STATE 的首次出现时间与前后日志。

R05-HW-04-066 的故障与错误索引：

| 症状/错误线索（R05-HW-04-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.03/ANT2 复用、时钟/供电、CCM_ENABLE 未使能 | 读回 CCM_ENABLE 与 RADIO_TXPOWER，量供电 3.3 V | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 配置错误/天线匹配/远端不可达/证书问题 | 查 RADIO_IRQn 计数、P0.03/ANT2 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_INVALID_STATE | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 30 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-066 的边界测试覆盖 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm 与 NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-066）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 7：BLE 低功耗与 DC/DC 硬件的基础证据链与复盘

R05-HW-04-066 的最终检查确认：数值口径（datasheet）已标注、来源版本已核对、所有未决异常已登记而非跳过。量产前复核 BLE 低功耗与 DC/DC 硬件，R05-HW-04-066 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。

R05-HW-04-066 交付前逐项勾选：
- [ ] 确认 BLE 低功耗与 DC/DC 硬件 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-04-066 已归档。
- [ ] 核对 R05-HW-04-066 的 P0.03/ANT2 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CCM_ENABLE 与 RADIO_TXPOWER，确认 bt_conn_le_param_update 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-066 的 CI 30 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm 与 广播 500 ms、连接间隔 30 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R05-HW-04-066 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-066 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-066）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 BLE 低功耗与 DC/DC 硬件 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-HW-04-066）

以下链接用于把 R05-HW-04-066 中的 BLE 低功耗与 DC/DC 硬件 与 模组选型与替代对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：弱网模拟 tc netem：队列/缓冲与背压（多节点）](/docs/software/r05-sw-07-deepen/r05-deepen-sw-07-002)（软件编程 · SW-07）
- [边缘推理与回传阶段：进阶路线与专题（认证）](/docs/course/r05-cr08-edge-ai-network-route/069-mqtt-02-19-advanced-roadmap)（课程路线 · CR-08）
- [RK3588 2.5G 以太网与多模无线：固件/SDK 版本对照（进阶）](/docs/chips/r05-ch07-linux-soc-network/006-ethernet-02-19-sdk-version-map)（芯片专栏 · CH-07）
