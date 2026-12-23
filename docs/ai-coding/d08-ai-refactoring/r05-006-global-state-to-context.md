---
title: "全局状态收拢到连接上下文：GNSS/NFC/ESP-NOW 实战"
description: "把散落的全局变量改成 per-connection context，支持多连接与测试隔离；结合 GNSS/NFC/ESP-NOW 外设联调（ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d08", "AI 辅助重构与迁移", "gnss-nfc", "topic/gnss", "topic/nfc"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "NMEA 0183 标准说明 · https://www.nmea.org/nmea-0183.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Android NFC NDEF 开发文档 · https://developer.android.com/develop/connectivity/nfc/nfc · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP-NOW 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_now.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF UART 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF SPI Master 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 全局状态收拢到连接上下文：GNSS/NFC/ESP-NOW 实战

「全局状态收拢到连接上下文：GNSS/NFC/ESP-NOW 实战」不假设读者已记住手册细节，因此把对象「GNSS/NFC/ESP-NOW 外设联调」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D08-new-006）。本页按全局状态收拢到连接上下文组织：验收命令为 `grep -rn '^static.*g_' src/`，通过标准为「无全局连接状态」，核验日期 2026-12-16；算例口径种子 8654 示例：帧长 22 B、CRC16=0xBD6E、RSSI -59 dBm、退避 16 s、输入约 574 token/输出约 134 token（示例单价折算 USD 0.000333）。

## 本页信息卡：全局状态收拢到连接上下文：GNSS…（D08-new-006）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | GNSS/NFC/ESP-NOW 外设联调 · 记录 D08-new-006 |
| 主题焦点 | 把散落的全局变量改成 per-connection context，支持多连接与测试隔离；结合 GNSS/NFC/ESP-NOW 外设联调（ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R… · 记录 D08-new-006 |
| 关键参数/锚点 | GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV… · 记录 D08-new-006 |
| 寄存器/环境/约束 | NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06… · 记录 D08-new-006 |
| 主验证命令 | `grep -rn '^static.*g_' src/` · 记录 D08-new-006 |
| 验收指标 | 无全局连接状态 · 记录 D08-new-006 |
| 适用版本/核验日期 | ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 / STM32G4 +…；核验日期：2026-12-16 · 记录 D08-new-006 |

## 硬件/网络参数速查：全局状态收拢到连接上下文：GNSS/NFC…（D08-new-006）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 / STM32G4 + NEO-M8N + NTAG213 | 页面对象 GNSS/NFC/ESP-NOW（D08-new-006） |
| 关键参数与范围 | GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV 0x03、短长度/0xFF 长长度；ESP-NOW 2.4 GHz 250 字节载荷、同信道 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | GNSS 冷启动 30–120 s、热启动 1–10 s、1 PPS；NFC 轮询 100–300 ms、读卡距离 <4 cm；ESP-NOW 发送回调 1–10 ms、无连接重试由应用实现 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | GNSS TX/RX、PPS、天线馈电 3.3 V；NFC 线圈 13.56 MHz 匹配电容、I2C SDA/SCL 上拉 4.7 kΩ；ESP-NOW 天线同 Wi-Fi 2.4 GHz 信道 | 按板级设计与数据手册检查 |
| 常用命令 | python3 -m serial.tools.miniterm /dev/ttyUSB0 9600 ; python3 nmea_checksum.py --port /dev/ttyUSB0 ; i2cdetect -y 1 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | ＄GPGGA,123519,4807.038,N,01131.000,E,1,08,0.9,545.4,M,46.9,M,,*47 ; ＄GPRMC,123519,A,4807.038,N,01131.000,E,022.4,084.4,230394,003.1,W*6A ; E (900) nmea: checksum mismatch… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | GNSS 天线室外 + u-center/串口监视 + NFC 手机/卡片 + 逻辑分析仪 I2C + 第二块 ESP32 做 ESP-NOW 对端 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 8654 示例：帧长 22 B、CRC16=0xBD6E、RSSI -59 dBm、退避 16 s、输入约 574 token/输出约 134 token（示例单价折算 USD 0.000333） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | nmea；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D08-new-006 的版本、链接与复查周期 |

## 事实与参数记录（D08-new-006）

- **事实 1：** 每个连接持有独立 context（句柄、缓冲区、状态、重试计数、超时），避免全局单例互串。（D08-new-006）
- **事实 2：** context 生命周期与连接绑定，创建/销毁集中管理并检查内存。（D08-new-006）
- **事实 3：** 日志带 conn_id 便于区分。（D08-new-006）
- **事实 4：** 为 context 写单元测试，模拟并发多连接。（D08-new-006）
- **事实 5：** NMEA 0183 语句以 ＄ 起始，* 后跟 2 位十六进制 XOR 校验（对 ＄ 与 * 之间的字符逐字节异或），以 CRLF 结束，句子通常 ≤82 字符。（D08-new-006）
- **事实 6：** NMEA GGA 字段依次包含 UTC 时间、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量（0 无效、1 GPS、2 差分、4 RTK 固定）、卫星数、HDOP、海拔等。（D08-new-006）
- **事实 7：** NMEA ddmm.mmmm 转十进制度公式：度 + 分/60；南纬/西经为负值，例如 4807.038,N → 48 + 7.038/60 = 48.1173°。（D08-new-006）
- **事实 8：** NFC Forum NDEF 记录头包含 MB、ME、CF、SR、IL、TNF 位；URI RTD 的 type 字段值为 'U'（0x55），TNF=0x01 表示 well-known。（D08-new-006）
- **事实 9：** 把散落的全局变量改成 per-connection context，支持多连接与测试隔离：本页采用 GNSS/NFC/ESP-NOW 外设联调作为落地对象，示例值均标注条件（D08-new-006）
- **事实 10：** 种子 8654 示例：帧长 22 B、CRC16=0xBD6E、RSSI -59 dBm、退避 16 s、输入约 574 token/输出约 134 token（示例单价折算 USD 0.000333）（D08-new-006）

## 场景拆解与工程边界：全局状态收拢到连接上下文：GNSS…（D08-new-006）

把「全局状态收拢到连接上下文：GNSS/NFC/ESP-NOW 实战」当作一次可复跑的小工程（D08-new-006）：对象 GNSS/NFC/ESP-NOW 外设联调，关键约束 GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…，并用全局状态收拢到连接上下文固定变量。（记录 S8654-1873/1） 团队复用时把本页的检查清单和模板放入 GNSS/NFC/ESP-NOW 外设联调的证据包，并在合并前核对权限、脱敏与成本口径。（记录 S8654-1873/2）

将并发 10 连接互不干扰列为 D08-new-006 的必填证据（编号 S8654-1873）。对 D08-new-006 的验收而言，定义 conn_ctx 结构体与创建/销毁 API；核对通过后登记 S8654-1873。围绕 D08-new-006，每个连接持有独立 context（句柄、缓冲区、状态、重试计数、超时），避免全局单例互串。（D08-new-006）；该条对应记录编号 S8654-1873。

执行全局状态收拢到连接上下文时注意：context 生命周期与连接绑定，创建/销毁集中管理并检查内存。（D08-new-006）；最终由 D08-new-006 的清单核验（S8654-1873）（补充：见「全局状态收拢到连接上下文：GNSS/NFC/ESP-NOW 实战」）。执行全局状态收拢到连接上下文时注意：为 context 写单元测试，模拟并发多连接。（D08-new-006）；最终由 D08-new-006 的清单核验（S8654-1873）（补充：见「全局状态收拢到连接上下文：GNSS/NFC/ESP-NOW 实战」）。编号 S8654-1873（D08-new-006）的算例条件：CRC16=0xBD6E，帧长 22 B，信号 -59 dBm，重试退避 16 s，预算 574+134 token（USD 0.000333）。

操作时先读 NMEA 0183 标准说明的版本与章节，再对照本地 `grep -rn '^static.*g_' src/` 输出；若结果不符，回到 NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI… 检查配置差异（补充：见「全局状态收拢到连接上下文：GNSS/NFC/ESP-NOW 实战」）。（记录 S8654-1873/3） 最终交付包含：证据包、命令记录、种子 8654 示例：帧长 22 B、CRC16=0xBD6E、RSSI -59 dBm、退避 16 s、输入约 574 token/输出约 134 token（示例单价折算 USD 0.000333） 的预算说明、风险清单与验收签字。（记录 S8654-1873/4）

现场核对项（D08-new-006）：NMEA GGA 字段依次包含 UTC 时间、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量（0 无效、1 GPS、2 差分、4 RTK 固定）、卫星数、HDOP、海拔等。（D08-new-006），同时保留 S8654-1873 的原始输出。执行全局状态收拢到连接上下文时注意：NFC Forum NDEF 记录头包含 MB、ME、CF、SR、IL、TNF 位；URI RTD 的 type 字段值为 'U'（0x55），TNF=0x01 表示 well-known。（D08-new-006）；最终由 D08-new-006 的清单核验（S8654-1873）（补充：见「全局状态收拢到连接上下文：GNSS/NFC/ESP-NOW 实战」）。工作底稿里应保留这一条：种子 8654 示例：帧长 22 B、CRC16=0xBD6E、RSSI -59 dBm、退避 16 s、输入约 574 token/输出约 134 token（示例单价折算 USD 0.000333）（D08-new-006）（D08-new-006 / S8654-1873）。对 D08-new-006 的预算口径（S8654-1873）：输入 574 token、输出 134 token、折算 USD 0.000333；伴随 0xBD6E/22 B/-59 dBm/16 s 的复算参数。

围绕「全局状态收拢到连接上下文：GNSS/NFC/ESP-NOW 实战」（记录 D08-new-006），工程对象是 GNSS/NFC/ESP-NOW 外设联调，本轮用全局状态收拢到连接上下文把现象、证据与验收拆成可复跑步骤，种子 8654 示例：帧长 22 B、CRC16=0xBD6E、RSSI -59 dBm、退避 16 s、输入约 574 token/输出约 134 token（示例单价折算 USD 0.000333）。（记录 S8654-1873/5） 记录 D08-new-006/S8654-1873 的示例参数：22 B 帧、0xBD6E 校验、-59 dBm、16 s 退避、574/134 token（USD 0.000333）。复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新（补充：见「全局状态收拢到连接上下文：GNSS/NFC/ESP-NOW 实战」）。（记录 S8654-1873/6）

复核 D08-new-006 时逐字确认：NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06；ESP-NOW 回调 esp_now_recv_cb_t（S8654-1873）。结合 GNSS/NFC/ESP-NOW 外设联调的现场条件，GNSS 天线室外 + u-center/串口监视 + NFC 手机/卡片 + 逻辑分析仪 I2C + 第二块 ESP32 做 ESP-NOW 对端；在 D08-new-006 中以 `grep -rn '^static.*g_' src/` 复验并登记 S8654-1873。在 D08-new-006 的证据表中补一行：典型故障现象：NMEA 校验和错误被丢弃（编号 S8654-1873）。

## 操作要点（8 条）（D08-new-006）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `grep -rn '^static.*g_' src/` 的退出码/摘要，再决定是否修改配置或代码。记录 D08-new-006：对象 GNSS/NFC/ESP-NOW 外设联调，方法全局状态收拢到连接上下文，验收命令 `grep -rn '^static.*g_' src/`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 global-state-to-context，来源锚点 NMEA 0183 标准说明，算例/预算种子 8654 示例：帧长 22 B、CRC16=0xBD6E、RSSI -59 dBm、退避 16 s、输入约 574 token/输出约 134 token（示例单价折算 USD 0.000333）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 8654 示例：帧长 22 B、CRC16=0xBD6E、RSSI -59 dBm、退避 16 s、输入约 574 token/输出约 134 token（示例单价折算 USD 0.000333） 仅用于说明计算口径。核验口径 D08-new-006：GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…；寄存器/字段 NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D08-new-006：先执行 `grep -rn '^static.*g_' src/` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D08-new-006）：无全局连接状态；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：context 释放后异步回调仍引用；次级风险：上下文过大导致栈溢出（改堆分配）。两者都应写成反例/失败注入并加入回归集。反例记录（D08-new-006）：context 释放后异步回调仍引用；次级风险上下文过大导致栈溢出（改堆分配）。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 8654 示例：帧长 22 B、CRC16=0xBD6E、RSSI -59 dBm、退避 16 s、输入约 574 token/输出约 134 token（示例单价折算 USD 0.000333） 记录。边界记录（D08-new-006）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `grep -rn '^static.*g_' src/` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D08-new-006）：下次重跑 `grep -rn '^static.*g_' src/`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D08-new-006）

以下命令按 GNSS/NFC/ESP-NOW 外设联调与全局状态收拢到连接上下文的路径改写后执行，输出与版本需保存到证据目录（记录 D08-new-006）。

```bash
grep -rn '^static.*g_' src/
pytest tests/conn_ctx.py -q
ss -tanp | wc -l
python3 -m serial.tools.miniterm /dev/ttyUSB0 9600
python3 nmea_checksum.py --port /dev/ttyUSB0
# 证据保存与校验：种子 8654 示例：帧长 22 B、CRC16=0xBD6E、RSSI -59 dBm、退避 16 s、输入约 574 token/输出约 134 token（示例单价折算 USD 0.000333）
sha256sum evidence_D08-new-006.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D08-new-006）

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

## 证据与判定表（D08-new-006）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「全局状态收拢到连接上下文：GNSS/NFC…」核对：GNSS 无定位 | 天线被遮挡/冷启动时间不足/供电不足 | 串口看 GGA 质量与卫星数 | 室外 2 min 内 quality≥1 且 satellites≥4 |
| 检查维度 2 | 「全局状态收拢到连接上下文：GNSS/NFC…」核对：NMEA 校验错误 | XOR 校验计算范围或换行处理错误 | 原始字节 + 校验脚本 | 每条句子校验通过率 100% |
| 检查维度 3 | 「全局状态收拢到连接上下文：GNSS/NFC…」核对：NFC 读不到 | 天线失谐/协议模式不匹配/距离远 | 示波器看 13.56 MHz 载波 + 手机测试 | NTAG 在 2 cm 内稳定识别 |
| 检查维度 4 | 「全局状态收拢到连接上下文：GNSS/NFC…」核对：无全局连接状态 | 是否满足「无全局连接状态」 | 命令 `grep -rn '^static.*g_' src/` 输出/日志 | 通过 / 需复核（D08-new-006） |
| 检查维度 5 | 「全局状态收拢到连接上下文：GNSS/NFC…」核对：并发 10 连接互不干扰 | 是否满足「并发 10 连接互不干扰」 | 命令 `grep -rn '^static.*g_' src/` 输出/日志 | 通过 / 需复核（D08-new-006） |

## 成本与时间口径（D08-new-006）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 574 token / 输出约 134 token | 按示例单价折算 USD 0.000333；种子 8654 示例：帧长 22 B、CRC16=0xBD6E、RSSI -59 dBm、退避 16 s、输入约 574 token/输出约 134 token（示例单价折算 USD 0.000333） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -59 dBm，帧长 22 B，CRC16=0xBD6E | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D08-new-006 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D08-new-006）

- **误区 1：** 把「context 释放后异步回调仍引用」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D08-new-006）。纠正：上下文过大导致栈溢出（改堆分配）（记录 D08-new-006）。
- **误区 2：** 未核对版本与来源就引用参数：NMEA 0183 标准说明的适用版本/章节需与 GNSS/NFC/ESP-NOW 外设联调匹配（D08-new-006）。纠正：共享静态缓冲区仍残留（记录 D08-new-006）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖上下文过大导致栈溢出（改堆分配），必须保留失败输出与 diff（D08-new-006）。纠正：日志无法区分连接（记录 D08-new-006）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 8654 示例：帧长 22 B、CRC16=0xBD6E、RSSI -59 dBm、退避 16 s、输入约 574 token/输出约 134 token（示例单价折算 USD 0.000333） 仅作口径说明，上板需仪器与环境记录（D08-new-006）。纠正：GNSS 天线无源/有源馈电不匹配或室内遮挡（记录 D08-new-006）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D08-new-006）。纠正：NMEA 校验和把 ＄ 或 * 计入或大小写处理错（记录 D08-new-006）。

## 验收核对表（D08-new-006）

- [ ] 无全局连接状态（D08-new-006）
- [ ] 并发 10 连接互不干扰（D08-new-006）
- [ ] 销毁后无 UAF/泄漏（D08-new-006）
- [ ] 测试可独立构造 context（D08-new-006）
- [ ] 室外 GNSS 1 Hz 稳定输出且校验误差 0（D08-new-006）
- [ ] NMEA 解析纬度/经度误差 <1e-4°（D08-new-006）
- [ ] 已保存 `grep -rn '^static.*g_' src/` 的原始输出、退出码与版本/日期（2026-12-16）（D08-new-006）
- [ ] 已核对 NMEA 0183 标准说明的适用版本/章节并标注来源（D08-new-006）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D08-new-006）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D08-new-006）

## 关联阅读（D08-new-006）

- 配套深化页：[r05-deepen-006-global-state-to-context-capture-perm.md](r05-deepen-006-global-state-to-context-capture-perm.md)
- 同模块关联：[r05-009-config-externalize.md](r05-009-config-externalize.md)
- 跨模块阅读 D11：[r05-001-local-vs-cloud-protocol.md](../d11-model-selection/r05-001-local-vs-cloud-protocol.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)
- 跨模块入口（D13）：[r05-001-secret-leak-triage.md](../d13-security-compliance/r05-001-secret-leak-triage.md)

## 来源与核验日期（D08-new-006）

以下来源用于「全局状态收拢到连接上下文：GNSS/NFC/ESP-NOW…」 口径核对（记录 D08-new-006），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- NMEA 0183 标准说明：[https://www.nmea.org/nmea-0183.html](https://www.nmea.org/nmea-0183.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-new-006）
- Android NFC NDEF 开发文档：[https://developer.android.com/develop/connectivity/nfc/nfc](https://developer.android.com/develop/connectivity/nfc/nfc)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-new-006）
- ESP-IDF ESP-NOW 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_now.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_now.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-new-006）
- ESP-IDF UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-new-006）
- ESP-IDF SPI Master 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-new-006）

---

**上一篇**：[OTA 升级项目阻塞轮询改造为事件循环指南](./r05-005-sync-to-event-loop.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MQTT 3.1.1/5 over TLS 联网与重连场景下的硬件抽象层与驱动解耦](./r05-007-hal-abstraction.md)
