---
title: "深化：依赖供应链与完整性校验：LoRaWAN 实战——版本升级回归"
description: "版本升级回归：围绕「依赖供应链与完整性校验：LoRaWAN 实战」补充 LoRa/LoRaWAN 入网与距离排错场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d13", "安全、隐私与合规许可", "lorawan", "topic/lorawan"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d13-security-compliance/r05-006-dependency-supply-chain.md"
sources:
  - "Semtech SX1276 产品页 · https://www.semtech.com/products/wireless-rf/lora-connect/sx1276 · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "LoRaWAN 规范 1.0.3 · https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF SPI Master 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 依赖供应链与完整性校验：LoRaWAN 实战——版本升级回归

「深化：依赖供应链与完整性校验：LoRaWAN 实战——版本升级回归」不假设读者已记住手册细节，因此把对象「LoRa/LoRaWAN 入网与距离排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D13-deepen-006）。本页按版本升级回归组织：验收命令为 `pip freeze > requirements.lock`，通过标准为「锁文件与哈希齐全」，核验日期 2026-12-16；算例口径种子 3739 示例：帧长 27 B、CRC16=0x5C2B、RSSI -94 dBm、退避 16 s、输入约 1259 token/输出约 499 token（示例单价折算 USD 0.000976）。

## 事实与参数锚点：深化：依赖供应链与完整性校验…（D13-deepen-006）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LoRa/LoRaWAN 入网与距离排错 · 记录 D13-deepen-006 |
| 主题焦点 | 版本升级回归：围绕「依赖供应链与完整性校验：LoRaWAN 实战」补充 LoRa/LoRaWAN 入网与距离排错场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D13-deepen-006 |
| 关键参数/锚点 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8… · 记录 D13-deepen-006 |
| 寄存器/环境/约束 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… · 记录 D13-deepen-006 |
| 主验证命令 | `pip freeze > requirements.lock` · 记录 D13-deepen-006 |
| 验收指标 | 锁文件与哈希齐全 · 记录 D13-deepen-006 |
| 适用版本/核验日期 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关；核验日期：2026-12-16 · 记录 D13-deepen-006 |

## 协议参数与错误码速查：深化：依赖供应链与完整性校验：LoRaWAN…（D13-deepen-006）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关 | 页面对象 LoRaWAN（D13-deepen-006） |
| 关键参数与范围 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8 symbol；发射功率典型 14 dBm（按地区规范） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 符号时间 Tsym=2^SF/BW：SF7/BW125=1.024 ms、SF12/BW125=32.768 ms；LoRaWAN RX1=1 s、RX2=2 s；JoinAccept 延迟 5 s/6 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SPI SCK/MISO/MOSI/NSS、DIO0/DIO1 中断、RESET、3.3 V 去耦、ANT 50 Ω π 型匹配、TCXO 供电可选 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700' ; mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v ; journalctl -u… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) lorawan: JoinRequest DevEUI=... DevNonce=0x1A2B ; W (6500) lorawan: JoinAccept not received, retry 1 ; E (9000) sx1276: SPI read RegOpMode=0x00 (expected 0x80) | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3739 示例：帧长 27 B、CRC16=0x5C2B、RSSI -94 dBm、退避 16 s、输入约 1259 token/输出约 499 token（示例单价折算 USD 0.000976） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | sx1276；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D13-deepen-006 的版本、链接与复查周期 |

## 10 条具体事实（D13-deepen-006）

- **事实 1：** 锁定依赖版本（lockfile/manifest）并记录来源 URL 与 SHA-256。（D13-deepen-006）
- **事实 2：** 优先官方仓库/签名发布，禁止随机镜像；更新前审查 diff 与许可证。（D13-deepen-006）
- **事实 3：** 构建可复现：固定工具链版本与容器镜像摘要。（D13-deepen-006）
- **事实 4：** 关注 CVE 通报，建立组件清单与升级窗口。（D13-deepen-006）
- **事实 5：** LoRa 符号时间 Tsym = 2^SF / BW：SF7 BW125 为 1.024 ms，SF12 BW125 为 32.768 ms。（D13-deepen-006）
- **事实 6：** SX1276 频率寄存器 RegFrf（0x06–0x08）满足 freq = Frf × 32 MHz / 2^19，例如 868.1 MHz 对应 Frf=0x6C8CCC 附近（按晶振校准）。（D13-deepen-006）
- **事实 7：** SX1276 RegOpMode（0x01）bit7=1 为 LoRa 模式，典型值 0x80；RegModemConfig1（0x1D）配置 BW 与 CR，RegModemConfig2（0x1E）配置 SF 与 CRC 使能。（D13-deepen-006）
- **事实 8：** LoRaWAN EU868 默认三个上行信道 868.1/868.3/868.5 MHz（BW125），支持 DR0(SF12)–DR5(SF7)；US915 使用 902–928 MHz，8 个下行信道 923.3–927.5 MHz。（D13-deepen-006）
- **事实 9：** 固定网络 SDK/库版本、校验哈希/签名，防供应链投毒：本页采用 LoRa/LoRaWAN 入网与距离排错作为落地对象，示例值均标注条件（D13-deepen-006）
- **事实 10：** 种子 3739 示例：帧长 27 B、CRC16=0x5C2B、RSSI -94 dBm、退避 16 s、输入约 1259 token/输出约 499 token（示例单价折算 USD 0.000976）（D13-deepen-006）

## 场景说明与限制条件：深化：依赖供应链与完整性校验…（D13-deepen-006）

围绕「深化：依赖供应链与完整性校验：LoRaWAN 实战——版本升级回归」（记录 D13-deepen-006），工程对象是 LoRa/LoRaWAN 入网与距离排错，本轮用版本升级回归把现象、证据与验收拆成可复跑步骤，种子 3739 示例：帧长 27 B、CRC16=0x5C2B、RSSI -94 dBm、退避 16 s、输入约 1259 token/输出约 499 token（示例单价折算 USD 0.000976）（补充：见「深化：依赖供应链与完整性校验：LoRaWAN 实战——版本升级回归」）。（记录 S3739-1841/1） 证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 Semtech SX1276 产品页的版本与访问日期。（记录 S3739-1841/2）

在 D13-deepen-006 的核查（编号 S3739-1841）中，SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack。对 D13-deepen-006 的验收而言，典型故障现象：上报距离只有 200 m；核对通过后登记 S3739-1841。现场记录要点：日志样例：I (1200) lorawan: JoinRequest DevEUI=... DevNonce=0x1A2B；填写时附上 D13-deepen-006 与编号 S3739-1841。

另一条可核验信息：日志样例：W (6500) lorawan: JoinAccept not received, retry 1；它决定 LoRa/LoRaWAN 入网与距离排错的排错顺序与回退点（D13-deepen-006 / S3739-1841）（补充：见「深化：依赖供应链与完整性校验：LoRaWAN 实战——版本升级回归」）。把上述事实落到 LoRa/LoRaWAN 入网与距离排错场景：直接从 master 拉取未锁定依赖，最终以 `pip freeze > requirements.lock` 输出复核（D13-deepen-006 / S3739-1841）。本页 S3739-1841 复算样例：0x5C2B（CRC16）、27 B 载荷、-94 dBm、16 s、1259/499 token、USD 0.000976，记录于 D13-deepen-006。

把正常与异常现象都转为可判定条目，并保存到 LoRa/LoRaWAN 入网与距离排错的证据目录；参数 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…（补充：见「深化：依赖供应链与完整性校验：LoRaWAN 实战——版本升级回归」）。（记录 S3739-1841/3） 本页 D13-deepen-006 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S3739-1841/4）

将抽样校验下载包签名/哈希列为 D13-deepen-006 的必填证据（编号 S3739-1841）。从风险控制角度，优先官方仓库/签名发布，禁止随机镜像；更新前审查 diff 与许可证。（D13-deepen-006）；在 D13-deepen-006 中把它写成失败注入或回归用例（S3739-1841）。对 D13-deepen-006 的验收而言，关注 CVE 通报，建立组件清单与升级窗口。（D13-deepen-006）；核对通过后登记 S3739-1841。本页 D13-deepen-006 的种子算例（S3739-1841）：帧长 27 B、CRC16=0x5C2B、RSSI -94 dBm、退避 16 s、输入约 1259 token/输出约 499 token（USD 0.000976）。

围绕「深化：依赖供应链与完整性校验：LoRaWAN 实战——版本升级回归」（记录 D13-deepen-006），工程对象是 LoRa/LoRaWAN 入网与距离排错，本轮用版本升级回归把现象、证据与验收拆成可复跑步骤，种子 3739 示例：帧长 27 B、CRC16=0x5C2B、RSSI -94 dBm、退避 16 s、输入约 1259 token/输出约 499 token（示例单价折算 USD 0.000976）（补充：见「深化：依赖供应链与完整性校验：LoRaWAN 实战——版本升级回归」）。（记录 S3739-1841/5） 编号 S3739-1841（D13-deepen-006）的算例条件：CRC16=0x5C2B，帧长 27 B，信号 -94 dBm，重试退避 16 s，预算 1259+499 token（USD 0.000976）。本页 D13-deepen-006 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S3739-1841/6）

围绕 D13-deepen-006，SX1276 频率寄存器 RegFrf（0x06–0x08）满足 freq = Frf × 32 MHz / 2^19，例如 868.1 MHz 对应 Frf=0x6C8CCC 附近（按晶振校准）。（D13-deepen-006）；该条对应记录编号 S3739-1841。结合 LoRa/LoRaWAN 入网与距离排错的现场条件，LoRaWAN EU868 默认三个上行信道 868.1/868.3/868.5 MHz（BW125），支持 DR0(SF12)–DR5(SF7)；US915 使用 902–928 MHz，8 个下行信道 923.3–927.5 MHz（补充：见「深化：依赖供应链与完整性校验：LoRaWAN 实战——版本升级回归」）。（D13-deepen-006）；在 D13-deepen-006 中以 `pip freeze > requirements.lock` 复验并登记 S3739-1841。对 D13-deepen-006 而言，种子 3739 示例：帧长 27 B、CRC16=0x5C2B、RSSI -94 dBm、退避 16 s、输入约 1259 token/输出约 499 token（示例单价折算 USD 0.000976）（D13-deepen-006），这是后续判定与回归的依据（S3739-1841）。

## 方法要点（8 条）（D13-deepen-006）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `pip freeze > requirements.lock` 的退出码/摘要，再决定是否修改配置或代码。记录 D13-deepen-006：对象 LoRa/LoRaWAN 入网与距离排错，方法版本升级回归，验收命令 `pip freeze > requirements.lock`。
2. **输入证据与上下文。** 把 Semtech SX1276 产品页的适用版本、章节与本地 `pip freeze > requirements.lock` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 dependency-supply-chain-upgrade-regression，来源锚点 Semtech SX1276 产品页，算例/预算种子 3739 示例：帧长 27 B、CRC16=0x5C2B、RSSI -94 dBm、退避 16 s、输入约 1259 token/输出约 499 token（示例单价折算 USD 0.000976）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 3739 示例：帧长 27 B、CRC16=0x5C2B、RSSI -94 dBm、退避 16 s、输入约 1259 token/输出约 499 token（示例单价折算 USD 0.000976） 仅用于说明计算口径。核验口径 D13-deepen-006：EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…；寄存器/字段 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D13-deepen-006：先执行 `pip freeze > requirements.lock` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖锁文件与哈希齐全与异常路径；保留 `pip freeze > requirements.lock` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D13-deepen-006）：锁文件与哈希齐全；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D13-deepen-006）：直接从 master 拉取未锁定依赖；次级风险使用来路不明二进制/模型。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 3739 示例：帧长 27 B、CRC16=0x5C2B、RSSI -94 dBm、退避 16 s、输入约 1259 token/输出约 499 token（示例单价折算 USD 0.000976） 记录。边界记录（D13-deepen-006）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D13-deepen-006）：下次重跑 `pip freeze > requirements.lock`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D13-deepen-006）

以下命令按 LoRa/LoRaWAN 入网与距离排错与版本升级回归的路径改写后执行，输出与版本需保存到证据目录（记录 D13-deepen-006）（补充：见「深化：依赖供应链与完整性校验：LoRaWAN 实战——版本升级回归」）。

```bash
pip freeze > requirements.lock
idf.py reconfigure && cat dependencies.lock 2>/dev/null || true
sha256sum -c checksums.txt
tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'
mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v
# 证据保存与校验：种子 3739 示例：帧长 27 B、CRC16=0x5C2B、RSSI -94 dBm、退避 16 s、输入约 1259 token/输出约 499 token（示例单价折算 USD 0.000976）
sha256sum evidence_D13-deepen-006.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D13-deepen-006）

```json
{
  "topic": "dependency-supply-chain",
  "domain": "lorawan",
  "steps": [
    "生成依赖清单与哈希锁定。",
    "配置构建仅允许批准源。"
  ],
  "checks": [
    "锁文件与哈希齐全",
    "来源白名单生效",
    "可复现构建验证"
  ],
  "source": "Semtech SX1276 产品页",
  "verified_at": "2026-12-16"
}
```

## 检查维度对照（D13-deepen-006）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：依赖供应链与完整性校验：LoRaWAN …」核对：OTAA join 失败 | DevEUI/AppEUI/AppKey 不匹配或网关未转发 JoinRequest | 网关日志 + Wireshark udp 1700 | JoinRequest 到达 network server 且 JoinAccept 在… |
| 检查维度 2 | 「深化：依赖供应链与完整性校验：LoRaWAN …」核对：网关收不到 uplink | 频点/带宽/SF/同步字与网络不一致 | 频谱仪 + SX1276 寄存器读回 | VPN 频点误差 <±10 kHz 且 BW/SF 匹配 |
| 检查维度 3 | 「深化：依赖供应链与完整性校验：LoRaWAN …」核对：距离短 | 天线匹配差、PA 配置低或环境遮挡 | 功率计测发射功率 + RSSI/SNR | 传导功率接近配置值，室外视距达到规格 |
| 检查维度 4 | 「深化：依赖供应链与完整性校验：LoRaWAN …」核对：锁文件与哈希齐全 | 是否满足「锁文件与哈希齐全」 | 命令 `pip freeze > requirements.lock` 输出/日志 | 通过 / 需复核（D13-deepen-006） |
| 检查维度 5 | 「深化：依赖供应链与完整性校验：LoRaWAN …」核对：来源白名单生效 | 是否满足「来源白名单生效」 | 命令 `pip freeze > requirements.lock` 输出/日志 | 通过 / 需复核（D13-deepen-006） |

## 预算与权限边界表（D13-deepen-006）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1259 token / 输出约 499 token | 按示例单价折算 USD 0.000976；种子 3739 示例：帧长 27 B、CRC16=0x5C2B、RSSI -94 dBm、退避 16 s、输入约 1259 token/输出约 499 token（示例单价折算 USD 0.000976） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -94 dBm，帧长 27 B，CRC16=0x5C2B | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D13-deepen-006 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D13-deepen-006）

- **误区 1：** 把「直接从 master 拉取未锁定依赖」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D13-deepen-006）。纠正：使用来路不明二进制/模型（记录 D13-deepen-006）。
- **误区 2：** 未核对版本与来源就引用参数：Semtech SX1276 产品页的适用版本/章节需与 LoRa/LoRaWAN 入网与距离排错匹配（D13-deepen-006）。纠正：构建环境不固定不可复现（记录 D13-deepen-006）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖使用来路不明二进制/模型，必须保留失败输出与 diff（D13-deepen-006）。纠正：忽略 CVE 通报（记录 D13-deepen-006）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3739 示例：帧长 27 B、CRC16=0x5C2B、RSSI -94 dBm、退避 16 s、输入约 1259 token/输出约 499 token（示例单价折算 USD 0.000976） 仅作口径说明，上板需仪器与环境记录（D13-deepen-006）。纠正：EU868 频点/占空比与地区参数不匹配（记录 D13-deepen-006）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D13-deepen-006）。纠正：AppKey/DevEUI 使用 LSB/MSB 字节序错误（记录 D13-deepen-006）。

## 验收检查清单（D13-deepen-006）

- [ ] 锁文件与哈希齐全（D13-deepen-006）
- [ ] 来源白名单生效（D13-deepen-006）
- [ ] 可复现构建验证（D13-deepen-006）
- [ ] 漏洞扫描有记录（D13-deepen-006）
- [ ] OTAA 3 次内入网成功且 DevAddr 正确（D13-deepen-006）
- [ ] 连续 100 帧上报丢包 <2%（D13-deepen-006）
- [ ] 已保存 `pip freeze > requirements.lock` 的原始输出、退出码与版本/日期（2026-12-16）（D13-deepen-006）
- [ ] 已核对 Semtech SX1276 产品页的适用版本/章节并标注来源（D13-deepen-006）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D13-deepen-006）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D13-deepen-006）

## 参考与互链（D13-deepen-006）

- 基础页：[r05-006-dependency-supply-chain.md](r05-006-dependency-supply-chain.md)
- 同模块关联：[r05-deepen-002-pcap-redaction-mcp-perm.md](r05-deepen-002-pcap-redaction-mcp-perm.md)
- 跨模块阅读 D16：[r05-001-team-network-debug-spec.md](../d16-team-governance/r05-001-team-network-debug-spec.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D15）：[r05-001-fw-wifi-provision.md](../d15-embedded-hardware/r05-001-fw-wifi-provision.md)
- 跨模块入口（D18）：[r05-001-checklist-wifi-provision.md](../d18-checklists-templates/r05-001-checklist-wifi-provision.md)

## 引用来源与核验（D13-deepen-006）

以下来源用于「深化：依赖供应链与完整性校验：LoRaWAN …」 口径核对（记录 D13-deepen-006），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Semtech SX1276 产品页：[https://www.semtech.com/products/wireless-rf/lora-connect/sx1276](https://www.semtech.com/products/wireless-rf/lora-connect/sx1276)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-006）
- LoRaWAN 规范 1.0.3：[https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/](https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-006）
- ESP-IDF SPI Master 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-006）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-006）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-006）

---

**上一篇**：[BLE GATT项目MCP 工具权限最小化指南——审计证据、合规与许可](./r05-deepen-005-mcp-tool-permissions-audit-license.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[以太网 PHY/RJ45 链路与 RMII场景下的日志留存与清理策略——跨工具同任务对照](./r05-deepen-007-log-retention-policy-cross-tool.md)
