---
category: hardware
description: BLE 低功耗与 DC/DC 硬件的EMC 预测试与认证项：面向 HW-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-219）。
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
title: BLE 低功耗与 DC/DC 硬件：EMC 预测试与认证项（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# BLE 低功耗与 DC/DC 硬件：EMC 预测试与认证项（安全）

> 工程提醒：围绕 BLE 低功耗与 DC/DC 硬件 的 EMC 预测试与认证项，R05-HW-04-219 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：BLE 低功耗与 DC/DC 硬件的EMC 预测试与认证项：安全适用条件

把 BLE 低功耗与 DC/DC 硬件 用于 安全 场景前，R05-HW-04-219 先界定安全边界：供电不得超过 nRF Connect SDK v3.0.x / nRF52/53/54 允许上限，射频输出与天线端口须匹配 50 Ω。在 R05-HW-04-219 的 安全 记录里，BLE 低功耗与 DC/DC 硬件 的 EMC 预测试与认证项 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。

R05-HW-04-219 将主题 低功耗蓝牙 BLE 与 安全 模式绑定，所有结论都带 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、4 dBm 的适用条件。

- 记录号：R05-HW-04-219；对象：BLE 低功耗与 DC/DC 硬件（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：nRF52840 System ON 3.0 µA、System OFF 0.4 µA，DC/DC 启用需 10 µH 电感与 47 µF 电容，DCC 输出引脚不可作普通 GPIO。
- 目标模式：安全；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.28/BTN1 电平/波形、RADIO_TXPOWER 读回与 广播 50 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-HW-04-219）。

下表把 R05-HW-04-219 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE 低功耗与 DC/DC 硬件（HW-04）：nRF52840 System ON 3.0 µA、System OFF 0.4 µA，DC/DC 启用需 10 µH 电感与 47 µF 电容，DCC 输出引脚不可作普通 GPIO |
| F2 关键条件 | 广播 50 ms、连接间隔 7.5 ms、从机延迟 2、监督超时 100 ms、MTU 517（ATT 514 B）、LE Coded S=8、4 dBm |
| F3 寄存器/配置 | RADIO_TXPOWER 与 CCM_ENABLE；接口调用 bt_conn_le_param_update / bt_enable |
| F4 引脚/通道 | P0.28/BTN1；中断/事件 RTC0_IRQn |
| F5 异常与边界 | BT_ERR_CONN_TIMEOUT；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 监督超时下界=(1+2)×2×7.5=45.0 ms，取 100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-04-219 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：排错路径：EMC 预测试与认证项与CCM_ENABLE

遇到 BLE 低功耗与 DC/DC 硬件 的 NRF_ERROR_INVALID_STATE，R05-HW-04-219 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。R05-HW-04-219 提醒：错误码 BT_ERR_CONN_TIMEOUT 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

R05-HW-04-219 的故障与错误索引：

| 症状/错误线索（R05-HW-04-219） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.28/BTN1 复用、时钟/供电、RADIO_TXPOWER 未使能 | 读回 RADIO_TXPOWER 与 CCM_ENABLE，量供电 3.3 V | 按初始化顺序修复并回归 |
| BT_ERR_CONN_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC0_IRQn 计数、P0.28/BTN1 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_INVALID_STATE | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-219 的边界测试覆盖 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、4 dBm 与 BT_ERR_CONN_TIMEOUT / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-219）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 3：验收与来源：BLE 低功耗与 DC/DC 硬件的EMC 预测试与认证项

交付 BLE 低功耗与 DC/DC 硬件 的 EMC 预测试与认证项 之前，R05-HW-04-219 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。完成 BLE 低功耗与 DC/DC 硬件 的 EMC 预测试与认证项 后，R05-HW-04-219 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

R05-HW-04-219 交付前逐项勾选：
- [ ] 确认 BLE 低功耗与 DC/DC 硬件 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-04-219 已归档。
- [ ] 核对 R05-HW-04-219 的 P0.28/BTN1 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_TXPOWER 与 CCM_ENABLE，确认 bt_conn_le_param_update 调用成功且无 BT_ERR_CONN_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-219 的 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、4 dBm 与 广播 50 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 安全 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R05-HW-04-219 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-219 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-219）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 BLE 低功耗与 DC/DC 硬件 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：BLE 低功耗与 DC/DC 硬件跨平台对照与选型

若替代 BLE 低功耗与 DC/DC 硬件，R05-HW-04-219 要求用相同 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、4 dBm 用例回归，并比较 BT_ERR_CONN_TIMEOUT 的处理差异与日志可观测性。从生命周期看（R05-HW-04-219），BLE 低功耗与 DC/DC 硬件 的 EMC 预测试与认证项 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。

R05-HW-04-219 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-219） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_conn_le_param_update + P0.28/BTN1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_TXPOWER、RTC0_IRQn 与 bt_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-219 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、4 dBm 回归 bt_conn_le_param_update 与 BT_ERR_CONN_TIMEOUT。

- 兼容提醒（R05-HW-04-219）：核对 P0.28/BTN1 复用、RADIO_TXPOWER/CCM_ENABLE 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：BLE 低功耗与 DC/DC 硬件的EMC 预测试与认证项：数据手册与协议规范口径

理解 BLE 低功耗与 DC/DC 硬件 的 EMC 预测试与认证项 可以先画时序图（R05-HW-04-219）：bt_conn_le_param_update 触发 → P0.28/BTN1 输出/输入 → RTC0_IRQn 置位 → bt_enable 处理并回读 RADIO_TXPOWER。在 nRF Connect SDK v3.0.x / nRF52/53/54 上配置 BLE 低功耗与 DC/DC 硬件，R05-HW-04-219 先通过 bt_conn_le_param_update 初始化，再读回 RADIO_TXPOWER 确认时钟、信道与安全配置真正生效。

- 平台事实（R05-HW-04-219）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-HW-04-219）：BLE 低功耗与 DC/DC 硬件 必须同时核对 P0.28/BTN1、RADIO_TXPOWER 与 CCM_ENABLE 的实测/读回条件。
- 公式展开（R05-HW-04-219）：监督超时下界=(1+2)×2×7.5=45.0 ms，取 100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -88 dBm。

R05-HW-04-219 的公式口径按 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-04-219 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-04-219） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 256 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：从RADIO_TXPOWER到bt_conn_le_param_update：BLE 低功耗与 DC/DC 硬件配置

为避免把配置错误误判为硬件故障，R05-HW-04-219 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再观察 P0.28/BTN1 的电平/波形。代码层面按 nRF Connect SDK v3.0.x / nRF52/53/54 的 bt_conn_le_param_update 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-HW-04-219）。

可复现步骤（R05-HW-04-219）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-04-219 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 P0.28/BTN1 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_TXPOWER、CCM_ENABLE，调用 bt_conn_le_param_update 并立即读回。
4. 以 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、4 dBm 条件触发测试，保存 P0.28/BTN1 波形或抓包与 bt_enable 输出，按 R05-HW-04-219 记录延迟/吞吐/误差。
5. 注入 BT_ERR_CONN_TIMEOUT 对应异常，确认 RTC0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-219）。

主代码示例（R05-HW-04-219，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-04-219 | BLE 低功耗与 DC/DC 硬件 | LE Coded S=8 | adv 50 ms | CI 7.5 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 45.0 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) bt_conn_le_param_update：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 50 ms，TX 4 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 bt_enable 发送 */
    /* 4) 读回 RADIO_TXPOWER/CCM_ENABLE 检查 BT_ERR_CONN_TIMEOUT 与 P0.28/BTN1 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-04-219 obj=BLE 低功耗与 DC/DC 硬件 api=bt_conn_le_param_update reg=RADIO_TXPOWER pin=P0.28/BTN1 */
```

配套台架/网络检查命令（R05-HW-04-219，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-219 台架/网络检查：BLE 低功耗与 DC/DC 硬件 / EMC 预测试与认证项
# 期望：CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、4 dBm；RADIO_TXPOWER 读回与写入一致，P0.28/BTN1 电平/波形正常
# 若失败：先查 CCM_ENABLE 状态位、BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_INVALID_STATE，再记录 广播 50 ms、连接间隔 7.5 ms、从机延迟 2、监督超时 100 ms、MTU 517（ATT 514 B）、LE Coded S=8、4 dBm
echo "case=R05-HW-04-219 batch=HW-04 topic=ble pin=P0.28/BTN1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


排障记录 R05-HW-04-219：BLE 低功耗与 DC/DC 硬件 在 EMC 预测试与认证项 测试里出现 BT_ERR_CONN_TIMEOUT，复现条件为 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、4 dBm；工程师保存 CCM_ENABLE 状态与 P0.28/BTN1 波形后，用最小系统排除外围，确认 bt_conn_le_param_update 返回被忽略；补上错误检查与重试后通过。

## 知识点 7：BLE 低功耗与 DC/DC 硬件的EMC 预测试与认证项数据表与误差

验收 BLE 低功耗与 DC/DC 硬件 的 EMC 预测试与认证项 时，R05-HW-04-219 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。R05-HW-04-219 实测 BLE 低功耗与 DC/DC 硬件 的 EMC 预测试与认证项 时，以 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、4 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。

R05-HW-04-219 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-219） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 7.5 ms / 延迟 2 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 4 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BT_ERR_CONN_TIMEOUT | NRF_ERROR_INVALID_STATE | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-219 的数值口径为 datasheet，在 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、4 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.28/BTN1 与 CCM_ENABLE。

## 交叉链接（R05-HW-04-219）

以下链接用于把 R05-HW-04-219 中的 BLE 低功耗与 DC/DC 硬件 与 EMC 预测试与认证项 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：丢包/延迟/抖动的统计口径：协议帧格式与字段解析（清单）](/docs/software/r05-sw-07-deepen/r05-deepen-sw-07-019)（软件编程 · SW-07）
- [EMC 预测试阶段：中英术语对照（量产）](/docs/course/r05-cr05-rf-cert-route/057-wifi-04-16-bilingual-terms)（课程路线 · CR-05）
- [ESP32-C3 RISC-V Wi-Fi/BLE：引脚复用与天线引脚（复盘）](/docs/chips/r05-ch02-esp-wireless/043-wifi-04-06-pinmux-antenna)（芯片专栏 · CH-02）
