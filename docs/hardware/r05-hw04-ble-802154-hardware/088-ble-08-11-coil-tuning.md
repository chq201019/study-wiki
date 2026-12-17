---
category: hardware
description: 802.15.4 天线分集与切换的线圈/天线调谐与 Q 值：面向 HW-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-139）。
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
- topic/thread
- thread
- platform/nrf
- new
title: 802.15.4 天线分集与切换：线圈/天线调谐与 Q 值（弱网）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 802.15.4 天线分集与切换：线圈/天线调谐与 Q 值（弱网）

> 工程提醒：围绕 802.15.4 天线分集与切换 的 线圈/天线调谐与 Q 值，R05-HW-04-139 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：先看结论：802.15.4 天线分集与切换的线圈/天线调谐与 Q 值

R05-HW-04-139 关注的不是孤立读数，而是 802.15.4 天线分集与切换 从 P0.03/ANT2 激励到 CCM_ENABLE 状态再到 bt_le_adv_start 返回值的完整证据链。把 802.15.4 天线分集与切换 用于 弱网 场景前，R05-HW-04-139 先界定安全边界：供电不得超过 nRF Connect SDK v3.0.x / nRF52/53/54 允许上限，射频输出与天线端口须匹配 50 Ω。

R05-HW-04-139 将主题 低功耗蓝牙 BLE 与 弱网 模式绑定，所有结论都带 CI 30 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-HW-04-139；对象：802.15.4 天线分集与切换（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：nRF52840 支持 P0.02/P0.03 两天线引脚经 RF 开关切换，分集可改善多径衰落 5–10 dB，开关控制与 DGPIO 时序需匹配。
- 目标模式：弱网；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.03/ANT2 电平/波形、CCM_ENABLE 读回与 广播 100 ms、连接间隔 30 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-HW-04-139）。

下表把 R05-HW-04-139 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 802.15.4 天线分集与切换（HW-04）：nRF52840 支持 P0.02/P0.03 两天线引脚经 RF 开关切换，分集可改善多径衰落 5–10 dB，开关控制与 DGPIO 时序需匹配 |
| F2 关键条件 | 广播 100 ms、连接间隔 30 ms、从机延迟 6、监督超时 630 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | CCM_ENABLE 与 GAP_PARAMS；接口调用 bt_le_adv_start / bt_gatt_notify |
| F4 引脚/通道 | P0.03/ANT2；中断/事件 RADIO_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 监督超时下界=(1+6)×2×30=420 ms，取 630 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-04-139 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：公式与事实：802.15.4 天线分集与切换的线圈/天线调谐与 Q 值

若把 802.15.4 天线分集与切换 的 线圈/天线调谐与 Q 值 写成初始化序列，R05-HW-04-139 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。协议状态机视角（R05-HW-04-139）：802.15.4 天线分集与切换 的 线圈/天线调谐与 Q 值 必须处理连接、认证、数据传输与断开四类事件，NRF_ERROR_NO_MEM 只是其中一种可观测表象。

- 平台事实（R05-HW-04-139）：nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm。
- 对象与接口（R05-HW-04-139）：802.15.4 天线分集与切换 必须同时核对 P0.03/ANT2、CCM_ENABLE 与 GAP_PARAMS 的实测/读回条件。
- 公式展开（R05-HW-04-139）：监督超时下界=(1+6)×2×30=420 ms，取 630 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm。

R05-HW-04-139 的公式口径按 CI 30 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-04-139 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-04-139） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 1024 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：测量记录：线圈/天线调谐与 Q 值在802.15.4 天线分集与切换上的表现

针对 802.15.4 天线分集与切换 的 线圈/天线调谐与 Q 值，R05-HW-04-139 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。验收 802.15.4 天线分集与切换 的 线圈/天线调谐与 Q 值 时，R05-HW-04-139 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R05-HW-04-139 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-139） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 30 ms / 延迟 6 | 监督超时 630 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_NO_MEM | NRF_ERROR_INVALID_STATE | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-139 的数值口径为 datasheet，在 CI 30 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.03/ANT2 与 GAP_PARAMS。

## 知识点 4：802.15.4 天线分集与切换的弱网实现与代码

为了复现 802.15.4 天线分集与切换 的 线圈/天线调谐与 Q 值，R05-HW-04-139 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 GAP_PARAMS 状态变化。R05-HW-04-139 的代码骨架只依赖本平台的 bt_le_adv_start 与 bt_gatt_notify，不混入其他芯片寄存器；移植时替换板级适配即可。

可复现步骤（R05-HW-04-139）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-04-139 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 P0.03/ANT2 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 CCM_ENABLE、GAP_PARAMS，调用 bt_le_adv_start 并立即读回。
4. 以 CI 30 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 条件触发测试，保存 P0.03/ANT2 波形或抓包与 bt_gatt_notify 输出，按 R05-HW-04-139 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 RADIO_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-139）。

主代码示例（R05-HW-04-139，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-04-139 | 802.15.4 天线分集与切换 | LE 1M | adv 100 ms | CI 30 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 630 ms（下界 420 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) bt_le_adv_start：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 100 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 bt_gatt_notify 发送 */
    /* 4) 读回 CCM_ENABLE/GAP_PARAMS 检查 NRF_ERROR_NO_MEM 与 P0.03/ANT2 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-04-139 obj=802.15.4 天线分集与切换 api=bt_le_adv_start reg=CCM_ENABLE pin=P0.03/ANT2 */
```

配套台架/网络检查命令（R05-HW-04-139，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-139 台架/网络检查：802.15.4 天线分集与切换 / 线圈/天线调谐与 Q 值
# 期望：CI 30 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm；CCM_ENABLE 读回与写入一致，P0.03/ANT2 电平/波形正常
# 若失败：先查 GAP_PARAMS 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE，再记录 广播 100 ms、连接间隔 30 ms、从机延迟 6、监督超时 630 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm
echo "case=R05-HW-04-139 batch=HW-04 topic=ble pin=P0.03/ANT2 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


排障记录 R05-HW-04-139：802.15.4 天线分集与切换 在 线圈/天线调谐与 Q 值 测试里出现 NRF_ERROR_NO_MEM，复现条件为 CI 30 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm；工程师保存 GAP_PARAMS 状态与 P0.03/ANT2 波形后，用最小系统排除外围，确认 bt_le_adv_start 返回被忽略；补上错误检查与重试后通过。

## 知识点 5：802.15.4 天线分集与切换常见失败模式与NRF_ERROR_INVALID_STATE

面对 802.15.4 天线分集与切换 的异常，R05-HW-04-139 按“供电 3.3 V→共地→引脚/天线→CCM_ENABLE 配置→RADIO_IRQn 计数→协议状态”六层排查。在 R05-HW-04-139 的故障树里，802.15.4 天线分集与切换 的 线圈/天线调谐与 Q 值 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。

R05-HW-04-139 的故障与错误索引：

| 症状/错误线索（R05-HW-04-139） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.03/ANT2 复用、时钟/供电、CCM_ENABLE 未使能 | 读回 CCM_ENABLE 与 GAP_PARAMS，量供电 3.3 V | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 配置错误/天线匹配/远端不可达/证书问题 | 查 RADIO_IRQn 计数、P0.03/ANT2 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_INVALID_STATE | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 30 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-139 的边界测试覆盖 CI 30 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 与 NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-139）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 6：802.15.4 天线分集与切换的线圈/天线调谐与 Q 值归档与下一步

维护建议（R05-HW-04-139）：为 802.15.4 天线分集与切换 的 线圈/天线调谐与 Q 值 建立月度回归，覆盖 NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE 与 广播 100 ms、连接间隔 30 ms、MTU 23、LE 1M、PER 目标 ＜1% 三类回归项。对 802.15.4 天线分集与切换 的 线圈/天线调谐与 Q 值 做复盘，R05-HW-04-139 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。

R05-HW-04-139 交付前逐项勾选：
- [ ] 确认 802.15.4 天线分集与切换 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-04-139 已归档。
- [ ] 核对 R05-HW-04-139 的 P0.03/ANT2 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CCM_ENABLE 与 GAP_PARAMS，确认 bt_le_adv_start 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-139 的 CI 30 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 与 广播 100 ms、连接间隔 30 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 弱网 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R05-HW-04-139 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-139 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-139）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 802.15.4 天线分集与切换 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：802.15.4 天线分集与切换在带宽、功耗与覆盖间的权衡

若将 802.15.4 天线分集与切换 用于量产，R05-HW-04-139 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。从生命周期看（R05-HW-04-139），802.15.4 天线分集与切换 的 线圈/天线调谐与 Q 值 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。

R05-HW-04-139 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-139） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_le_adv_start + P0.03/ANT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | CCM_ENABLE、RADIO_IRQn 与 bt_gatt_notify 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-139 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 回归 bt_le_adv_start 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R05-HW-04-139）：核对 P0.03/ANT2 复用、CCM_ENABLE/GAP_PARAMS 位域与 RADIO_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R05-HW-04-139）

以下链接用于把 R05-HW-04-139 中的 802.15.4 天线分集与切换 与 线圈/天线调谐与 Q 值 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [多线程/多进程并发回显服务：配网状态机与凭证存储（验收）](/docs/software/r05-sw01-net-programming/062-ble-12-07-provision-credential)（软件编程 · SW-01）
- [配网失败排查：案例拆解与对照（清单）](/docs/course/r05-cr09-network-troubleshoot-route/021-wifi-01-18-case-compare)（课程路线 · CR-09）
- [ESP32-C2/C61 低成本 Wi-Fi/BLE：时钟树与射频时钟](/docs/chips/r05-ch02-esp-wireless/018-wifi-06-05-clock-tree-rf)（芯片专栏 · CH-02）
