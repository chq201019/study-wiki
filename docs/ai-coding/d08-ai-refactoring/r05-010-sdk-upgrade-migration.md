---
title: "GNSS/NFC/ESP-NOW项目SDK/协议栈升级迁移指南"
description: "从旧 SDK/协议栈升级到新版本（ESP-IDF 5.x、Zephyr/NCS、LwIP 2.1）时的风险控制；结合 GNSS/NFC/ESP-NOW 外设联调（ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI…（核验日期 2026-12-16）。"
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

# GNSS/NFC/ESP-NOW项目SDK/协议栈升级迁移指南

「GNSS/NFC/ESP-NOW项目SDK/协议栈升级迁移指南」不假设读者已记住手册细节，因此把对象「GNSS/NFC/ESP-NOW 外设联调」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D08-new-010）。本页按 SDK/协议栈升级迁移组织：验收命令为 `idf.py --version && git submodule status`，通过标准为「基线指标对比无退化」，核验日期 2026-12-16；算例口径种子 9042 示例：帧长 50 B、CRC16=0x2DB2、RSSI -62 dBm、退避 4 s、输入约 962 token/输出约 522 token（示例单价折算 USD 0.000915）。

## 场景事实卡：GNSS/NFC/ESP-NOW项目SD…（D08-new-010）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | GNSS/NFC/ESP-NOW 外设联调 · 记录 D08-new-010 |
| 主题焦点 | 从旧 SDK/协议栈升级到新版本（ESP-IDF 5.x、Zephyr/NCS、LwIP 2.1）时的风险控制；结合 GNSS/NFC/ESP-NOW 外设联调（ESP32-S3 + GNSS 模组（UART）+… · 记录 D08-new-010 |
| 关键参数/锚点 | GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV… · 记录 D08-new-010 |
| 寄存器/环境/约束 | NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06… · 记录 D08-new-010 |
| 主验证命令 | `idf.py --version && git submodule status` · 记录 D08-new-010 |
| 验收指标 | 基线指标对比无退化 · 记录 D08-new-010 |
| 适用版本/核验日期 | ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 / STM32G4 +…；核验日期：2026-12-16 · 记录 D08-new-010 |

## 关键字段与命令速查表：GNSS/NFC/ESP-NOW项目SDK…（D08-new-010）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 / STM32G4 + NEO-M8N + NTAG213 | 页面对象 GNSS/NFC/ESP-NOW（D08-new-010） |
| 关键参数与范围 | GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV 0x03、短长度/0xFF 长长度；ESP-NOW 2.4 GHz 250 字节载荷、同信道 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | GNSS 冷启动 30–120 s、热启动 1–10 s、1 PPS；NFC 轮询 100–300 ms、读卡距离 <4 cm；ESP-NOW 发送回调 1–10 ms、无连接重试由应用实现 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | GNSS TX/RX、PPS、天线馈电 3.3 V；NFC 线圈 13.56 MHz 匹配电容、I2C SDA/SCL 上拉 4.7 kΩ；ESP-NOW 天线同 Wi-Fi 2.4 GHz 信道 | 按板级设计与数据手册检查 |
| 常用命令 | python3 -m serial.tools.miniterm /dev/ttyUSB0 9600 ; python3 nmea_checksum.py --port /dev/ttyUSB0 ; i2cdetect -y 1 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | ＄GPGGA,123519,4807.038,N,01131.000,E,1,08,0.9,545.4,M,46.9,M,,*47 ; ＄GPRMC,123519,A,4807.038,N,01131.000,E,022.4,084.4,230394,003.1,W*6A ; E (900) nmea: checksum mismatch… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | GNSS 天线室外 + u-center/串口监视 + NFC 手机/卡片 + 逻辑分析仪 I2C + 第二块 ESP32 做 ESP-NOW 对端 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 9042 示例：帧长 50 B、CRC16=0x2DB2、RSSI -62 dBm、退避 4 s、输入约 962 token/输出约 522 token（示例单价折算 USD 0.000915） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | nmea；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D08-new-010 的版本、链接与复查周期 |

## 具体事实（10 项）（D08-new-010）

- **事实 1：** 升级前冻结基线：版本标签、构建命令、测试结果、pcap 与功耗数据。（D08-new-010）
- **事实 2：** 逐项核对破坏性变更：API 重命名、默认配置（TCP MSS/MBEDTLS/LwIP 选项）、分区表与 bootloader 要求。（D08-new-010）
- **事实 3：** 分阶段升级：工具链→SDK→自研组件，每阶段跑回归与弱网测试。（D08-new-010）
- **事实 4：** 保留可回退的旧构建产物与锁文件，记录新版本已知问题。（D08-new-010）
- **事实 5：** NMEA 0183 语句以 ＄ 起始，* 后跟 2 位十六进制 XOR 校验（对 ＄ 与 * 之间的字符逐字节异或），以 CRLF 结束，句子通常 ≤82 字符。（D08-new-010）
- **事实 6：** NMEA GGA 字段依次包含 UTC 时间、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量（0 无效、1 GPS、2 差分、4 RTK 固定）、卫星数、HDOP、海拔等。（D08-new-010）
- **事实 7：** NMEA ddmm.mmmm 转十进制度公式：度 + 分/60；南纬/西经为负值，例如 4807.038,N → 48 + 7.038/60 = 48.1173°。（D08-new-010）
- **事实 8：** NFC Forum NDEF 记录头包含 MB、ME、CF、SR、IL、TNF 位；URI RTD 的 type 字段值为 'U'（0x55），TNF=0x01 表示 well-known。（D08-new-010）
- **事实 9：** 从旧 SDK/协议栈升级到新版本（ESP-IDF 5.x、Zephyr/NCS、LwIP 2.1）时的风险控制：本页采用 GNSS/NFC/ESP-NOW 外设联调作为落地对象，示例值均标注条件（D08-new-010）
- **事实 10：** 种子 9042 示例：帧长 50 B、CRC16=0x2DB2、RSSI -62 dBm、退避 4 s、输入约 962 token/输出约 522 token（示例单价折算 USD 0.000915）（D08-new-010）

## 场景拆解与适用边界：GNSS/NFC/ESP-NOW项目SD…（D08-new-010）

页面 D08-new-010 以 GNSS/NFC/ESP-NOW 外设联调为中心，不做范围外改动；主线 SDK/协议栈升级迁移，种子 9042 示例：帧长 50 B、CRC16=0x2DB2、RSSI -62 dBm、退避 4 s、输入约 962 token/输出约 522 token（示例单价折算 USD 0.000915）。（记录 S9042-8068/1） 执行顺序采用单变量：先记录基线 `idf.py --version && git submodule status`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录。（记录 S9042-8068/2）

现场核对项（D08-new-010）：日志样例：＄GPGGA,123519,4807.038,N,01131.000,E,1,08,0.9,545.4,M,46.9,M,,*47，同时保留 S9042-8068 的原始输出。检查 D08-new-010 时不要漏掉：日志样例：E (900) nmea: checksum mismatch got=0x2A expected=0x47；把它对应到编号 S9042-8068 的命令输出。现场记录要点：分区表/bootloader 不兼容；填写时附上 D08-new-010 与编号 S9042-8068。

在 GNSS/NFC/ESP-NOW 外设联调任务里，升级后行为回归无基线对比，随后用 D08-new-010/S9042-8068 的记录对照预期。另一条可核验信息：分步升级并跑主机+硬件回归；它决定 GNSS/NFC/ESP-NOW 外设联调的排错顺序与回退点（D08-new-010 / S9042-8068）。记录 D08-new-010/S9042-8068 的示例参数：50 B 帧、0x2DB2 校验、-62 dBm、4 s 退避、962/522 token（USD 0.000915）。

每条结论都对应 NMEA 0183 标准说明的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D08-new-010）（补充：见「GNSS/NFC/ESP-NOW项目SDK/协议栈升级迁移指南」）。（记录 S9042-8068/3） 关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写。（记录 S9042-8068/4）

现场记录要点：逐项核对破坏性变更：API 重命名、默认配置（TCP MSS/MBEDTLS/LwIP 选项）、分区表与 bootloader 要求。（D08-new-010）；填写时附上 D08-new-010 与编号 S9042-8068（补充：见「GNSS/NFC/ESP-NOW项目SDK/协议栈升级迁移指南」）。执行 SDK/协议栈升级迁移时注意：保留可回退的旧构建产物与锁文件，记录新版本已知问题。（D08-new-010）；最终由 D08-new-010 的清单核验（S9042-8068）。现场记录要点：NMEA GGA 字段依次包含 UTC 时间、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量（0 无效、1 GPS、2 差分、4 RTK 固定）、卫星数、HDOP、海拔等。（D08-new-010）；填写时附上 D08-new-010 与编号 S9042-8068（补充：见「GNSS/NFC/ESP-NOW项目SDK/协议栈升级迁移指南」）。示例值核对行（D08-new-010 / S9042-8068）：50 B、CRC16=0x2DB2、-62 dBm、退避 4 s、token 962/522、费用 USD 0.000915。

把「GNSS/NFC/ESP-NOW项目SDK/协议栈升级迁移指南」当作一次可复跑的小工程（D08-new-010）：对象 GNSS/NFC/ESP-NOW 外设联调，关键约束 GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…，并用 SDK/协议栈升级迁移固定变量。（记录 S9042-8068/5） 本页 S9042-8068 复算样例：0x2DB2（CRC16）、50 B 载荷、-62 dBm、4 s、962/522 token、USD 0.000915，记录于 D08-new-010。复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新（补充：见「GNSS/NFC/ESP-NOW项目SDK/协议栈升级迁移指南」）。（记录 S9042-8068/6）

在 D08-new-010 的证据表中补一行：NFC Forum NDEF 记录头包含 MB、ME、CF、SR、IL、TNF 位；URI RTD 的 type 字段值为 'U'（0x55），TNF=0x01 表示 well-known。（D08-new-010）（编号 S9042-8068）。结合 GNSS/NFC/ESP-NOW 外设联调的现场条件，种子 9042 示例：帧长 50 B、CRC16=0x2DB2、RSSI -62 dBm、退避 4 s、输入约 962 token/输出约 522 token（示例单价折算 USD 0.000915）（D08-new-010）；在 D08-new-010 中以 `idf.py --version && git submodule status` 复验并登记 S9042-8068。把以下内容写入 D08-new-010 的复现记录：NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06；ESP-NOW 回调 esp_now_recv_cb_t（S9042-8068）。

## 核心操作要点（8 条）（D08-new-010）

1. **范围与完成定义。** 处理「GNSS/NFC/ESP-NOW项目SDK/协议栈升级迁移指南」时先固定完成定义：以 `idf.py --version && git submodule status` 复跑并满足「基线指标对比无退化」，改动范围限定在 GNSS/NFC/ESP-NOW 外设联调，不顺手修改无关模块。记录 D08-new-010：对象 GNSS/NFC/ESP-NOW 外设联调，方法 SDK/协议栈升级迁移，验收命令 `idf.py --version && git submodule status`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 NMEA 0183 标准说明，噪声日志先裁剪并保留行号。本页输入标识 sdk-upgrade-migration，来源锚点 NMEA 0183 标准说明，算例/预算种子 9042 示例：帧长 50 B、CRC16=0x2DB2、RSSI -62 dBm、退避 4 s、输入约 962 token/输出约 522 token（示例单价折算 USD 0.000915）。
3. **事实参数与口径。** 参数与寄存器以 NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI… 为准，写清单位、位宽与条件（如 GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…）；涉及写 1 清除/只读位需回读确认。核验口径 D08-new-010：GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…；寄存器/字段 NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `idf.py --version && git submodule status` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D08-new-010：先执行 `idf.py --version && git submodule status` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D08-new-010）：基线指标对比无退化；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：默认 LwIP/MBEDTLS 配置变化导致 RAM 不足；次级风险：API 弃用未处理。两者都应写成反例/失败注入并加入回归集。反例记录（D08-new-010）：默认 LwIP/MBEDTLS 配置变化导致 RAM 不足；次级风险 API 弃用未处理。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D08-new-010）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D08-new-010）：下次重跑 `idf.py --version && git submodule status`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D08-new-010）

以下命令按 GNSS/NFC/ESP-NOW 外设联调与 SDK/协议栈升级迁移的路径改写后执行，输出与版本需保存到证据目录（记录 D08-new-010）。

```bash
idf.py --version && git submodule status
west manifest --freeze
pytest -q && ctest --output-on-failure
python3 -m serial.tools.miniterm /dev/ttyUSB0 9600
python3 nmea_checksum.py --port /dev/ttyUSB0
# 证据保存与校验：种子 9042 示例：帧长 50 B、CRC16=0x2DB2、RSSI -62 dBm、退避 4 s、输入约 962 token/输出约 522 token（示例单价折算 USD 0.000915）
sha256sum evidence_D08-new-010.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D08-new-010）

```json
{
  "topic": "sdk-upgrade-migration",
  "domain": "gnss-nfc",
  "steps": [
    "记录旧版本基线与锁文件。",
    "阅读迁移指南并列出受影响 API/配置。"
  ],
  "checks": [
    "基线指标对比无退化",
    "编译 0 警告新增",
    "弱网/OTA 回归通过"
  ],
  "source": "NMEA 0183 标准说明",
  "verified_at": "2026-12-16"
}
```

## 检查维度对照（D08-new-010）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「GNSS/NFC/ESP-NOW项目SDK…」核对：GNSS 无定位 | 天线被遮挡/冷启动时间不足/供电不足 | 串口看 GGA 质量与卫星数 | 室外 2 min 内 quality≥1 且 satellites≥4 |
| 检查维度 2 | 「GNSS/NFC/ESP-NOW项目SDK…」核对：NMEA 校验错误 | XOR 校验计算范围或换行处理错误 | 原始字节 + 校验脚本 | 每条句子校验通过率 100% |
| 检查维度 3 | 「GNSS/NFC/ESP-NOW项目SDK…」核对：NFC 读不到 | 天线失谐/协议模式不匹配/距离远 | 示波器看 13.56 MHz 载波 + 手机测试 | NTAG 在 2 cm 内稳定识别 |
| 检查维度 4 | 「GNSS/NFC/ESP-NOW项目SDK…」核对：基线指标对比无退化 | 是否满足「基线指标对比无退化」 | 命令 `idf.py --version && git submodule status` 输出… | 通过 / 需复核（D08-new-010） |
| 检查维度 5 | 「GNSS/NFC/ESP-NOW项目SDK…」核对：编译 0 警告新增 | 是否满足「编译 0 警告新增」 | 命令 `idf.py --version && git submodule status` 输出… | 通过 / 需复核（D08-new-010） |

## token/重试预算表（D08-new-010）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 962 token / 输出约 522 token | 按示例单价折算 USD 0.000915；种子 9042 示例：帧长 50 B、CRC16=0x2DB2、RSSI -62 dBm、退避 4 s、输入约 962 token/输出约 522 token（示例单价折算 USD 0.000915） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -62 dBm，帧长 50 B，CRC16=0x2DB2 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D08-new-010 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D08-new-010）

- **误区 1：** 把「默认 LwIP/MBEDTLS 配置变化导致 RAM 不足」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D08-new-010）。纠正：API 弃用未处理（记录 D08-new-010）。
- **误区 2：** 未核对版本与来源就引用参数：NMEA 0183 标准说明的适用版本/章节需与 GNSS/NFC/ESP-NOW 外设联调匹配（D08-new-010）。纠正：分区表/bootloader 不兼容（记录 D08-new-010）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 API 弃用未处理，必须保留失败输出与 diff（D08-new-010）。纠正：升级后行为回归无基线对比（记录 D08-new-010）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 9042 示例：帧长 50 B、CRC16=0x2DB2、RSSI -62 dBm、退避 4 s、输入约 962 token/输出约 522 token（示例单价折算 USD 0.000915） 仅作口径说明，上板需仪器与环境记录（D08-new-010）。纠正：GNSS 天线无源/有源馈电不匹配或室内遮挡（记录 D08-new-010）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D08-new-010）。纠正：NMEA 校验和把 ＄ 或 * 计入或大小写处理错（记录 D08-new-010）。

## 验收核对表（D08-new-010）

- [ ] 基线指标对比无退化（D08-new-010）
- [ ] 编译 0 警告新增（D08-new-010）
- [ ] 弱网/OTA 回归通过（D08-new-010）
- [ ] 可回退旧构建（D08-new-010）
- [ ] 室外 GNSS 1 Hz 稳定输出且校验误差 0（D08-new-010）
- [ ] NMEA 解析纬度/经度误差 <1e-4°（D08-new-010）
- [ ] 已保存 `idf.py --version && git submodule status` 的原始输出、退出码与版本/日期（2026-12-16）（D08-new-010）
- [ ] 已核对 NMEA 0183 标准说明的适用版本/章节并标注来源（D08-new-010）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D08-new-010）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D08-new-010）

## 相关页面（D08-new-010）

- 同模块关联：[r05-002-raw-to-socket-lwip.md](r05-002-raw-to-socket-lwip.md)
- 跨模块阅读 D11：[r05-001-local-vs-cloud-protocol.md](../d11-model-selection/r05-001-local-vs-cloud-protocol.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)
- 跨模块入口（D13）：[r05-001-secret-leak-triage.md](../d13-security-compliance/r05-001-secret-leak-triage.md)

## 来源与核验日期（D08-new-010）

以下来源用于「GNSS/NFC/ESP-NOW项目SDK/协议栈升级迁移指南」 口径核对（记录 D08-new-010），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- NMEA 0183 标准说明：[https://www.nmea.org/nmea-0183.html](https://www.nmea.org/nmea-0183.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-new-010）
- Android NFC NDEF 开发文档：[https://developer.android.com/develop/connectivity/nfc/nfc](https://developer.android.com/develop/connectivity/nfc/nfc)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-new-010）
- ESP-IDF ESP-NOW 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_now.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_now.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-new-010）
- ESP-IDF UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-new-010）
- ESP-IDF SPI Master 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-new-010）

---

**上一篇**：[专题：网络配置外置与校验（OTA 升级）](./r05-009-config-externalize.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AT 指令迁移到原生 SDK：OTA 升级实战——失败案例复盘](./r05-deepen-001-migrate-at-to-sdk-failure-postmortem.md)
