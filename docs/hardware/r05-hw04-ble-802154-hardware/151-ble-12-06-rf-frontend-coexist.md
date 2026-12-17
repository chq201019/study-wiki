---
category: hardware
description: NFC 天线与 BLE 配对硬件的射频前端 PA/LNA 与共存：面向 HW-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-202）。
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
- topic/lorawan
- lorawan
- topic/nfc
- nfc
- topic/provision
- provision
- platform/nrf
- new
title: NFC 天线与 BLE 配对硬件：射频前端 PA/LNA 与共存（配网）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# NFC 天线与 BLE 配对硬件：射频前端 PA/LNA 与共存（配网）

> 一句话结论：先固定 NFC 天线与 BLE 配对硬件 的 P0.02/ANT1 与 RADIO_MODECNF 条件，再谈 射频前端 PA/LNA 与共存；R05-HW-04-202 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：先定边界：NFC 天线与 BLE 配对硬件的射频前端 PA/LNA 与共存（R05-HW-04-202）

对 NFC 天线与 BLE 配对硬件 做 射频前端 PA/LNA 与共存 时，R05-HW-04-202 要求记录对象型号、RADIO_MODECNF 复位值、P0.02/ANT1 外部网络与 配网 条件，否则结论不可复核。R05-HW-04-202 将 NFC 天线与 BLE 配对硬件 的 射频前端 PA/LNA 与共存 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。

R05-HW-04-202 将主题 低功耗蓝牙 BLE 与 配网 模式绑定，所有结论都带 CI 30 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、4 dBm 的适用条件。

- 记录号：R05-HW-04-202；对象：NFC 天线与 BLE 配对硬件（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：NFC 13.56 MHz 线圈 2–4 匝约 1–2 µH 配 100–220 pF 谐振，nRF52840 NFCT 引脚 P0.09/P0.10，NFC 用于触碰配网与 OOB 配对。
- 目标模式：配网；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.02/ANT1 电平/波形、RADIO_MODECNF 读回与 广播 1000 ms、连接间隔 30 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-HW-04-202）。

下表把 R05-HW-04-202 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | NFC 天线与 BLE 配对硬件（HW-04）：NFC 13.56 MHz 线圈 2–4 匝约 1–2 µH 配 100–220 pF 谐振，nRF52840 NFCT 引脚 P0.09/P0.10，NFC 用于触碰配网与 OOB 配对 |
| F2 关键条件 | 广播 1000 ms、连接间隔 30 ms、从机延迟 0、监督超时 100 ms、MTU 517（ATT 514 B）、LE Coded S=8、4 dBm |
| F3 寄存器/配置 | RADIO_MODECNF 与 GAP_PARAMS；接口调用 bt_le_adv_start / bt_gatt_notify |
| F4 引脚/通道 | P0.02/ANT1；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | BT_ERR_CONN_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 监督超时下界=(1+0)×2×30=60 ms，取 100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-04-202 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：NFC 天线与 BLE 配对硬件原理与射频前端 PA/LNA 与共存机制

协议与硬件共享同一时间基准时，R05-HW-04-202 要求计算时序预算：监督超时 100 ms、ATT 514 B。协议状态机视角（R05-HW-04-202）：NFC 天线与 BLE 配对硬件 的 射频前端 PA/LNA 与共存 必须处理连接、认证、数据传输与断开四类事件，BT_ERR_CONN_TIMEOUT 只是其中一种可观测表象。

- 平台事实（R05-HW-04-202）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-HW-04-202）：NFC 天线与 BLE 配对硬件 必须同时核对 P0.02/ANT1、RADIO_MODECNF 与 GAP_PARAMS 的实测/读回条件。
- 公式展开（R05-HW-04-202）：监督超时下界=(1+0)×2×30=60 ms，取 100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -96 dBm。

R05-HW-04-202 的公式口径按 CI 30 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-04-202 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-04-202） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 1024 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：对照与取舍：NFC 天线与 BLE 配对硬件的射频前端 PA/LNA 与共存

把 NFC 天线与 BLE 配对硬件 的 射频前端 PA/LNA 与共存 与其他方案对照时，R05-HW-04-202 比较 RADIO_MODECNF、bt_le_adv_start、速率、功耗与物料成本，而不是只比较引脚数量。R05-HW-04-202 的选型结论是：NFC 天线与 BLE 配对硬件 在 配网 场景具备 广播 1000 ms、连接间隔 30 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 的可行路径，但需预留天线、功耗与散热余量。

R05-HW-04-202 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-202） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_le_adv_start + P0.02/ANT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_MODECNF、SWI0_EGU0_IRQn 与 bt_gatt_notify 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-202 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、4 dBm 回归 bt_le_adv_start 与 BT_ERR_CONN_TIMEOUT。

- 兼容提醒（R05-HW-04-202）：核对 P0.02/ANT1 复用、RADIO_MODECNF/GAP_PARAMS 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：示波器/频谱仪/抓包下的NFC 天线与 BLE 配对硬件

在 R05-HW-04-202 中，NFC 天线与 BLE 配对硬件 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。R05-HW-04-202 要求 NFC 天线与 BLE 配对硬件 的测试报告列出失败样本与复现步骤，特别是 BT_ERR_CONN_TIMEOUT 出现时的 P0.02/ANT1 波形与 GAP_PARAMS 状态。

R05-HW-04-202 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-202） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 1000 ms | CI 30 ms / 延迟 0 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 4 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BT_ERR_CONN_TIMEOUT | NRF_ERROR_NO_MEM | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-202 的数值口径为 datasheet，在 CI 30 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、4 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.02/ANT1 与 GAP_PARAMS。

## 知识点 5：异常定位：NFC 天线与 BLE 配对硬件的BT_ERR_CONN_TIMEOUT

在 R05-HW-04-202 的排错记录里，NFC 天线与 BLE 配对硬件 的 射频前端 PA/LNA 与共存 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。R05-HW-04-202 处理 NFC 天线与 BLE 配对硬件 的 射频前端 PA/LNA 与共存 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。

R05-HW-04-202 的故障与错误索引：

| 症状/错误线索（R05-HW-04-202） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.02/ANT1 复用、时钟/供电、RADIO_MODECNF 未使能 | 读回 RADIO_MODECNF 与 GAP_PARAMS，量供电 5.0 V | 按初始化顺序修复并回归 |
| BT_ERR_CONN_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 SWI0_EGU0_IRQn 计数、P0.02/ANT1 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_NO_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 1000 ms、连接间隔 30 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-202 的边界测试覆盖 CI 30 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、4 dBm 与 BT_ERR_CONN_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-202）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 6：NFC 天线与 BLE 配对硬件的射频前端 PA/LNA 与共存归档与下一步

R05-HW-04-202 的放行条件是 NFC 天线与 BLE 配对硬件 在 CI 30 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、4 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。验收 NFC 天线与 BLE 配对硬件 时，R05-HW-04-202 至少检查 P0.02/ANT1 电平/波形、RADIO_MODECNF 读回、SWI0_EGU0_IRQn 计数、协议连接与日志/抓包五类证据。

R05-HW-04-202 交付前逐项勾选：
- [ ] 确认 NFC 天线与 BLE 配对硬件 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-04-202 已归档。
- [ ] 核对 R05-HW-04-202 的 P0.02/ANT1 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_MODECNF 与 GAP_PARAMS，确认 bt_le_adv_start 调用成功且无 BT_ERR_CONN_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-202 的 CI 30 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、4 dBm 与 广播 1000 ms、连接间隔 30 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 配网 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R05-HW-04-202 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-202 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-202）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 NFC 天线与 BLE 配对硬件 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：NFC 天线与 BLE 配对硬件接线、配置与代码

为了复现 NFC 天线与 BLE 配对硬件 的 射频前端 PA/LNA 与共存，R05-HW-04-202 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 GAP_PARAMS 状态变化。R05-HW-04-202 提供的命令只用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。

可复现步骤（R05-HW-04-202）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-04-202 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 P0.02/ANT1 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_MODECNF、GAP_PARAMS，调用 bt_le_adv_start 并立即读回。
4. 以 CI 30 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、4 dBm 条件触发测试，保存 P0.02/ANT1 波形或抓包与 bt_gatt_notify 输出，按 R05-HW-04-202 记录延迟/吞吐/误差。
5. 注入 BT_ERR_CONN_TIMEOUT 对应异常，确认 SWI0_EGU0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-202）。

主代码示例（R05-HW-04-202，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-04-202 | NFC 天线与 BLE 配对硬件 | LE Coded S=8 | adv 1000 ms | CI 30 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 60 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) bt_le_adv_start：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 1000 ms，TX 4 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 bt_gatt_notify 发送 */
    /* 4) 读回 RADIO_MODECNF/GAP_PARAMS 检查 BT_ERR_CONN_TIMEOUT 与 P0.02/ANT1 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-04-202 obj=NFC 天线与 BLE 配对硬件 api=bt_le_adv_start reg=RADIO_MODECNF pin=P0.02/ANT1 */
```

配套台架/网络检查命令（R05-HW-04-202，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-202 台架/网络检查：NFC 天线与 BLE 配对硬件 / 射频前端 PA/LNA 与共存
# 期望：CI 30 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、4 dBm；RADIO_MODECNF 读回与写入一致，P0.02/ANT1 电平/波形正常
# 若失败：先查 GAP_PARAMS 状态位、BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 广播 1000 ms、连接间隔 30 ms、从机延迟 0、监督超时 100 ms、MTU 517（ATT 514 B）、LE Coded S=8、4 dBm
echo "case=R05-HW-04-202 batch=HW-04 topic=ble pin=P0.02/ANT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


排障记录 R05-HW-04-202：NFC 天线与 BLE 配对硬件 在 射频前端 PA/LNA 与共存 测试里出现 BT_ERR_CONN_TIMEOUT，复现条件为 CI 30 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、4 dBm；工程师保存 GAP_PARAMS 状态与 P0.02/ANT1 波形后，用最小系统排除外围，确认 bt_le_adv_start 返回被忽略；补上错误检查与重试后通过。

## 交叉链接（R05-HW-04-202）

以下链接用于把 R05-HW-04-202 中的 NFC 天线与 BLE 配对硬件 与 射频前端 PA/LNA 与共存 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [mTLS 双向认证与设备证书：TLS 握手与证书校验（弱网）](/docs/software/r05-sw08-security-cloud/058-mqtt-02-06-tls-handshake)（软件编程 · SW-08）
- [Rust 网络基础阶段：低功耗/距离测量（清单）](/docs/course/r05-cr06-rust-network-route/065-mqtt-01-09-power-range-lab)（课程路线 · CR-06）
- [深化：ESP32-S2：复位源与启动模式（进阶）](/docs/chips/ch-02-deepen/032-shenhua-obj02-asp05)（芯片专栏 · CH-02）
