---
title: "深化：全局状态收拢到连接上下文：GNSS/NFC/ESP-NOW 实战——抓包/串口命令审批与沙箱"
description: "抓包/串口命令审批与沙箱：围绕「全局状态收拢到连接上下文：GNSS/NFC/ESP-NOW 实战」补充 GNSS/NFC/ESP-NOW 外设联调场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d08", "AI 辅助重构与迁移", "gnss-nfc", "topic/gnss", "topic/nfc"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d08-ai-refactoring/r05-006-global-state-to-context.md"
sources:
  - "NMEA 0183 标准说明 · https://www.nmea.org/nmea-0183.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Android NFC NDEF 开发文档 · https://developer.android.com/develop/connectivity/nfc/nfc · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP-NOW 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_now.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF UART 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF SPI Master 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 全局状态收拢到连接上下文：GNSS/NFC/ESP-NOW 实战——抓包/串口命令审批与沙箱

「深化：全局状态收拢到连接上下文：GNSS/NFC/ESP-NOW 实战——抓包/串口命令审批与沙箱」不假设读者已记住手册细节，因此把对象「GNSS/NFC/ESP-NOW 外设联调」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D08-deepen-006）。本页按抓包/串口命令审批与沙箱组织：验收命令为 `grep -rn '^static.*g_' src/`，通过标准为「无全局连接状态」，核验日期 2026-12-16；算例口径种子 8667 示例：帧长 35 B、CRC16=0xEB6B、RSSI -72 dBm、退避 4 s、输入约 587 token/输出约 147 token（示例单价折算 USD 0.000352）。

## 场景锚点与输入事实：深化：全局状态收拢到连接上下文：GNSS…（D08-deepen-006）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | GNSS/NFC/ESP-NOW 外设联调 · 记录 D08-deepen-006 |
| 主题焦点 | 抓包/串口命令审批与沙箱：围绕「全局状态收拢到连接上下文：GNSS/NFC/ESP-NOW 实战」补充 GNSS/NFC/ESP-NOW 外设联调场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D08-deepen-006 |
| 关键参数/锚点 | GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV… · 记录 D08-deepen-006 |
| 寄存器/环境/约束 | NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06… · 记录 D08-deepen-006 |
| 主验证命令 | `grep -rn '^static.*g_' src/` · 记录 D08-deepen-006 |
| 验收指标 | 无全局连接状态 · 记录 D08-deepen-006 |
| 适用版本/核验日期 | ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 / STM32G4 +…；核验日期：2026-12-16 · 记录 D08-deepen-006 |

## 关键字段与命令速查表：深化：全局状态收拢到连接上下文：GNSS…（D08-deepen-006）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 / STM32G4 + NEO-M8N + NTAG213 | 页面对象 GNSS/NFC/ESP-NOW（D08-deepen-006） |
| 关键参数与范围 | GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV 0x03、短长度/0xFF 长长度；ESP-NOW 2.4 GHz 250 字节载荷、同信道 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | GNSS 冷启动 30–120 s、热启动 1–10 s、1 PPS；NFC 轮询 100–300 ms、读卡距离 <4 cm；ESP-NOW 发送回调 1–10 ms、无连接重试由应用实现 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | GNSS TX/RX、PPS、天线馈电 3.3 V；NFC 线圈 13.56 MHz 匹配电容、I2C SDA/SCL 上拉 4.7 kΩ；ESP-NOW 天线同 Wi-Fi 2.4 GHz 信道 | 按板级设计与数据手册检查 |
| 常用命令 | python3 -m serial.tools.miniterm /dev/ttyUSB0 9600 ; python3 nmea_checksum.py --port /dev/ttyUSB0 ; i2cdetect -y 1 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | ＄GPGGA,123519,4807.038,N,01131.000,E,1,08,0.9,545.4,M,46.9,M,,*47 ; ＄GPRMC,123519,A,4807.038,N,01131.000,E,022.4,084.4,230394,003.1,W*6A ; E (900) nmea: checksum mismatch… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | GNSS 天线室外 + u-center/串口监视 + NFC 手机/卡片 + 逻辑分析仪 I2C + 第二块 ESP32 做 ESP-NOW 对端 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 8667 示例：帧长 35 B、CRC16=0xEB6B、RSSI -72 dBm、退避 4 s、输入约 587 token/输出约 147 token（示例单价折算 USD 0.000352） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | nmea；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D08-deepen-006 的版本、链接与复查周期 |

## 事实与参数记录（D08-deepen-006）

- **事实 1：** 每个连接持有独立 context（句柄、缓冲区、状态、重试计数、超时），避免全局单例互串。（D08-deepen-006）
- **事实 2：** context 生命周期与连接绑定，创建/销毁集中管理并检查内存。（D08-deepen-006）
- **事实 3：** 日志带 conn_id 便于区分。（D08-deepen-006）
- **事实 4：** 为 context 写单元测试，模拟并发多连接。（D08-deepen-006）
- **事实 5：** NMEA 0183 语句以 ＄ 起始，* 后跟 2 位十六进制 XOR 校验（对 ＄ 与 * 之间的字符逐字节异或），以 CRLF 结束，句子通常 ≤82 字符。（D08-deepen-006）
- **事实 6：** NMEA GGA 字段依次包含 UTC 时间、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量（0 无效、1 GPS、2 差分、4 RTK 固定）、卫星数、HDOP、海拔等。（D08-deepen-006）
- **事实 7：** NMEA ddmm.mmmm 转十进制度公式：度 + 分/60；南纬/西经为负值，例如 4807.038,N → 48 + 7.038/60 = 48.1173°。（D08-deepen-006）
- **事实 8：** NFC Forum NDEF 记录头包含 MB、ME、CF、SR、IL、TNF 位；URI RTD 的 type 字段值为 'U'（0x55），TNF=0x01 表示 well-known。（D08-deepen-006）
- **事实 9：** 把散落的全局变量改成 per-connection context，支持多连接与测试隔离：本页采用 GNSS/NFC/ESP-NOW 外设联调作为落地对象，示例值均标注条件（D08-deepen-006）
- **事实 10：** 种子 8667 示例：帧长 35 B、CRC16=0xEB6B、RSSI -72 dBm、退避 4 s、输入约 587 token/输出约 147 token（示例单价折算 USD 0.000352）（D08-deepen-006）

## 场景拆解与适用边界：深化：全局状态收拢到连接上下文：GNSS…（D08-deepen-006）

本页 D08-deepen-006 的讨论边界限定在 GNSS/NFC/ESP-NOW 外设联调：不做无关 refactor，只围绕抓包/串口命令审批与沙箱收集可验证证据，种子 8667 示例：帧长 35 B、CRC16=0xEB6B、RSSI -72 dBm、退避 4 s、输入约 587 token/输出约 147 token（示例单价折算 USD 0.000352）。（记录 S8667-6175/1） 每条结论都对应 NMEA 0183 标准说明的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D08-deepen-006）。（记录 S8667-6175/2）

对 D08-deepen-006 而言，种子 8667 示例：帧长 35 B、CRC16=0xEB6B、RSSI -72 dBm、退避 4 s、输入约 587 token/输出约 147 token（示例单价折算 USD 0.000352）（D08-deepen-006），这是后续判定与回归的依据（S8667-6175）。将 NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06；ESP-NOW 回调 esp_now_recv_cb_t 列为 D08-deepen-006 的必填证据（编号 S8667-6175）。复核 D08-deepen-006 时逐字确认：GNSS 天线室外 + u-center/串口监视 + NFC 手机/卡片 + 逻辑分析仪 I2C + 第二块 ESP32 做 ESP-NOW 对端（S8667-6175）。

从 GNSS/NFC/ESP-NOW 外设联调的观测点出发，典型故障现象：GNSS 无定位/坐标跳变；D08-deepen-006 的复跑结果记入 S8667-6175。另一条可核验信息：典型故障现象：NFC 手机读不到标签；它决定 GNSS/NFC/ESP-NOW 外设联调的排错顺序与回退点（D08-deepen-006 / S8667-6175）。记录 D08-deepen-006/S8667-6175 的示例参数：35 B 帧、0xEB6B 校验、-72 dBm、4 s 退避、587/147 token（USD 0.000352）。

每条结论都对应 NMEA 0183 标准说明的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D08-deepen-006）（补充：见「深化：全局状态收拢到连接上下文：GNSS/NFC/ESP-NOW 实战——抓包/串口命令审批与沙箱」）。（记录 S8667-6175/3） 完成后把本页 D08-deepen-006 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S8667-6175/4）

检查 D08-deepen-006 时不要漏掉：日志样例：＄GPRMC,123519,A,4807.038,N,01131.000,E,022.4,084.4,230394,003.1,W*6A；把它对应到编号 S8667-6175 的命令输出。从 GNSS/NFC/ESP-NOW 外设联调的观测点出发，context 释放后异步回调仍引用；D08-deepen-006 的复跑结果记入 S8667-6175。检查 D08-deepen-006 时不要漏掉：并发 10 连接互不干扰；把它对应到编号 S8667-6175 的命令输出。对 D08-deepen-006 的预算口径（S8667-6175）：输入 587 token、输出 147 token、折算 USD 0.000352；伴随 0xEB6B/35 B/-72 dBm/4 s 的复算参数。

「深化：全局状态收拢到连接上下文：GNSS/NFC/ESP-NOW 实战——抓包…」（D08-deepen-006）不假设读者记住手册细节，先把 GNSS/NFC/ESP-NOW 外设联调的寄存器/协议字段与抓包/串口命令审批与沙箱的观测点放到同一证据目录。（记录 S8667-6175/5） 对 D08-deepen-006 的预算口径（S8667-6175）：输入 587 token、输出 147 token、折算 USD 0.000352；伴随 0xEB6B/35 B/-72 dBm/4 s 的复算参数。验收以「无全局连接状态」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径。（记录 S8667-6175/6）

复核 D08-deepen-006 时逐字确认：定义 conn_ctx 结构体与创建/销毁 API（S8667-6175）。在执行记录中补充：每个连接持有独立 context（句柄、缓冲区、状态、重试计数、超时），避免全局单例互串。（D08-deepen-006），并由 D08-deepen-006 的验收清单核对（S8667-6175）。检查 D08-deepen-006 时不要漏掉：日志带 conn_id 便于区分。（D08-deepen-006）；把它对应到编号 S8667-6175 的命令输出。

## 交付要点（8 条）（D08-deepen-006）

1. **范围与完成定义。** 处理「深化：全局状态收拢到连接上下文：GNSS/NFC/ESP-NOW 实战——抓包…」时先固定完成定义：以 `grep -rn '^static.*g_' src/` 复跑并满足「无全局连接状态」，改动范围限定在 GNSS/NFC/ESP-NOW 外设联调，不顺手修改无关模块。记录 D08-deepen-006：对象 GNSS/NFC/ESP-NOW 外设联调，方法抓包/串口命令审批与沙箱，验收命令 `grep -rn '^static.*g_' src/`。
2. **输入证据与上下文。** 把 NMEA 0183 标准说明的适用版本、章节与本地 `grep -rn '^static.*g_' src/` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 global-state-to-context-capture-perm，来源锚点 NMEA 0183 标准说明，算例/预算种子 8667 示例：帧长 35 B、CRC16=0xEB6B、RSSI -72 dBm、退避 4 s、输入约 587 token/输出约 147 token（示例单价折算 USD 0.000352）。
3. **事实参数与口径。** 引用官方来源 NMEA 0183 标准说明时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D08-deepen-006：GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…；寄存器/字段 NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `grep -rn '^static.*g_' src/` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D08-deepen-006：先执行 `grep -rn '^static.*g_' src/` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D08-deepen-006）：无全局连接状态；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D08-deepen-006）：context 释放后异步回调仍引用；次级风险上下文过大导致栈溢出（改堆分配）。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D08-deepen-006）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `grep -rn '^static.*g_' src/` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D08-deepen-006）：下次重跑 `grep -rn '^static.*g_' src/`，更新来源日期与遗留项清单。

## 可执行示例与模板（D08-deepen-006）

以下命令按 GNSS/NFC/ESP-NOW 外设联调与抓包/串口命令审批与沙箱的路径改写后执行，输出与版本需保存到证据目录（记录 D08-deepen-006）（补充：见「深化：全局状态收拢到连接上下文：GNSS/NFC/ESP-NOW 实战——抓包/串口命令审批与沙箱」）。

```bash
grep -rn '^static.*g_' src/
pytest tests/conn_ctx.py -q
ss -tanp | wc -l
python3 -m serial.tools.miniterm /dev/ttyUSB0 9600
python3 nmea_checksum.py --port /dev/ttyUSB0
# 证据保存与校验：种子 8667 示例：帧长 35 B、CRC16=0xEB6B、RSSI -72 dBm、退避 4 s、输入约 587 token/输出约 147 token（示例单价折算 USD 0.000352）
sha256sum evidence_D08-deepen-006.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D08-deepen-006）

```json
{
  "topic": "global-state-to-context",
  "domain": "gnss-nfc",
  "steps": [
    "盘点全局变量与共享缓冲。",
    "定义 conn_ctx 结构体与创建/销毁 API。"
  ],
  "checks": [
    "无全局连接状态",
    "并发 10 连接互不干扰",
    "销毁后无 UAF/泄漏"
  ],
  "source": "NMEA 0183 标准说明",
  "verified_at": "2026-12-16"
}
```

## 核对、判定与证据矩阵（D08-deepen-006）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：全局状态收拢到连接上下文：GNSS/NFC…」核对：GNSS 无定位 | 天线被遮挡/冷启动时间不足/供电不足 | 串口看 GGA 质量与卫星数 | 室外 2 min 内 quality≥1 且 satellites≥4 |
| 检查维度 2 | 「深化：全局状态收拢到连接上下文：GNSS/NFC…」核对：NMEA 校验错误 | XOR 校验计算范围或换行处理错误 | 原始字节 + 校验脚本 | 每条句子校验通过率 100% |
| 检查维度 3 | 「深化：全局状态收拢到连接上下文：GNSS/NFC…」核对：NFC 读不到 | 天线失谐/协议模式不匹配/距离远 | 示波器看 13.56 MHz 载波 + 手机测试 | NTAG 在 2 cm 内稳定识别 |
| 检查维度 4 | 「深化：全局状态收拢到连接上下文：GNSS/NFC…」核对：无全局连接状态 | 是否满足「无全局连接状态」 | 命令 `grep -rn '^static.*g_' src/` 输出/日志 | 通过 / 需复核（D08-deepen-006） |
| 检查维度 5 | 「深化：全局状态收拢到连接上下文：GNSS/NFC…」核对：并发 10 连接互不干扰 | 是否满足「并发 10 连接互不干扰」 | 命令 `grep -rn '^static.*g_' src/` 输出/日志 | 通过 / 需复核（D08-deepen-006） |

## 资源与成本口径（D08-deepen-006）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 587 token / 输出约 147 token | 按示例单价折算 USD 0.000352；种子 8667 示例：帧长 35 B、CRC16=0xEB6B、RSSI -72 dBm、退避 4 s、输入约 587 token/输出约 147 token（示例单价折算 USD 0.000352） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -72 dBm，帧长 35 B，CRC16=0xEB6B | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D08-deepen-006 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D08-deepen-006）

- **误区 1：** 把「context 释放后异步回调仍引用」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D08-deepen-006）。纠正：上下文过大导致栈溢出（改堆分配）（记录 D08-deepen-006）。
- **误区 2：** 未核对版本与来源就引用参数：NMEA 0183 标准说明的适用版本/章节需与 GNSS/NFC/ESP-NOW 外设联调匹配（D08-deepen-006）。纠正：共享静态缓冲区仍残留（记录 D08-deepen-006）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖上下文过大导致栈溢出（改堆分配），必须保留失败输出与 diff（D08-deepen-006）。纠正：日志无法区分连接（记录 D08-deepen-006）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 8667 示例：帧长 35 B、CRC16=0xEB6B、RSSI -72 dBm、退避 4 s、输入约 587 token/输出约 147 token（示例单价折算 USD 0.000352） 仅作口径说明，上板需仪器与环境记录（D08-deepen-006）。纠正：GNSS 天线无源/有源馈电不匹配或室内遮挡（记录 D08-deepen-006）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D08-deepen-006）。纠正：NMEA 校验和把 ＄ 或 * 计入或大小写处理错（记录 D08-deepen-006）。

## 验收核对表（D08-deepen-006）

- [ ] 无全局连接状态（D08-deepen-006）
- [ ] 并发 10 连接互不干扰（D08-deepen-006）
- [ ] 销毁后无 UAF/泄漏（D08-deepen-006）
- [ ] 测试可独立构造 context（D08-deepen-006）
- [ ] 室外 GNSS 1 Hz 稳定输出且校验误差 0（D08-deepen-006）
- [ ] NMEA 解析纬度/经度误差 <1e-4°（D08-deepen-006）
- [ ] 已保存 `grep -rn '^static.*g_' src/` 的原始输出、退出码与版本/日期（2026-12-16）（D08-deepen-006）
- [ ] 已核对 NMEA 0183 标准说明的适用版本/章节并标注来源（D08-deepen-006）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D08-deepen-006）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D08-deepen-006）

## 相关页面（D08-deepen-006）

- 基础页：[r05-006-global-state-to-context.md](r05-006-global-state-to-context.md)
- 同模块关联：[r05-deepen-001-migrate-at-to-sdk-failure-postmortem.md](r05-deepen-001-migrate-at-to-sdk-failure-postmortem.md)
- 跨模块阅读 D11：[r05-001-local-vs-cloud-protocol.md](../d11-model-selection/r05-001-local-vs-cloud-protocol.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)
- 跨模块入口（D13）：[r05-001-secret-leak-triage.md](../d13-security-compliance/r05-001-secret-leak-triage.md)

## 来源与访问日期（D08-deepen-006）

以下来源用于「深化：全局状态收拢到连接上下文：GNSS/NFC/ESP-NOW…」 口径核对（记录 D08-deepen-006），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- NMEA 0183 标准说明：[https://www.nmea.org/nmea-0183.html](https://www.nmea.org/nmea-0183.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-deepen-006）
- Android NFC NDEF 开发文档：[https://developer.android.com/develop/connectivity/nfc/nfc](https://developer.android.com/develop/connectivity/nfc/nfc)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-deepen-006）
- ESP-IDF ESP-NOW 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_now.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_now.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-deepen-006）
- ESP-IDF UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-deepen-006）
- ESP-IDF SPI Master 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-deepen-006）

---

**上一篇**：[OTA 升级项目阻塞轮询改造为事件循环指南——网络出口、代理与离线回退](./r05-deepen-005-sync-to-event-loop-egress-offline.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MQTT 3.1.1/5 over TLS 联网与重连场景下的硬件抽象层与驱动解耦——MC](./r05-deepen-007-hal-abstraction-mcp-perm.md)
