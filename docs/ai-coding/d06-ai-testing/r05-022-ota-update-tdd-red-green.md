---
title: "TDD 红绿重构循环模板：OTA 升级验证矩阵"
description: "无线 OTA 升级、签名与回滚（ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区 + RAUC/SWUpdate）的TDD 红绿重构循环：测试边界…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "ota-update", "topic/ota"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "ESP-IDF OTA 升级文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 分区表文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF Secure Boot v2 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF esp_http_client 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 系统时间文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 9110 HTTP 语义 · https://www.rfc-editor.org/rfc/rfc9110.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# TDD 红绿重构循环模板：OTA 升级验证矩阵

「TDD 红绿重构循环模板：OTA 升级验证矩阵」不假设读者已记住手册细节，因此把对象「无线 OTA 升级、签名与回滚」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D06-new-022）。本页按 TDD 红绿重构循环组织：验收命令为 `idf.py partition-table && idf.py partition-table-flash`，通过标准为「TDD 顺序：先写失败测试（Red）→ 最小实现通过（Green）→ 在测试保护下重构（Refactor）（补充：见「TDD 红绿重构循环模板：OTA 升级验证矩阵」）。」，核验日期 2026-12-16；算例口径种子 8188 示例：帧长 36 B、CRC16=0x393C、RSSI -88 dBm、退避 8 s、输入约 1508 token/输出约 148 token（示例单价折算 USD 0.00063）。

## 本页信息卡：TDD 红绿重构循环模板：OTA…（D06-new-022）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 无线 OTA 升级、签名与回滚 · 记录 D06-new-022 |
| 主题焦点 | 无线 OTA 升级、签名与回滚（ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区 + RAUC… · 记录 D06-new-022 |
| 关键参数/锚点 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态… · 记录 D06-new-022 |
| 寄存器/环境/约束 | esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认… · 记录 D06-new-022 |
| 主验证命令 | `idf.py partition-table && idf.py partition-table-flash` · 记录 D06-new-022 |
| 验收指标 | TDD 顺序：先写失败测试（Red）→ 最小实现通过（Green）→ 在测试保护下重构（Refactor）。· 记录 D06-new-022 |
| 适用版本/核验日期 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区…；核验日期：2026-12-16 · 记录 D06-new-022 |

## 协议字段与现象速查：TDD 红绿重构循环模板：OTA…（D06-new-022）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区 + RAUC/SWUpdate | 页面对象 OTA 升级（D06-new-022） |
| 关键参数与范围 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态 NEW→PENDING_VERIFY→VALID/ABORTED；HTTPS 证书校验与 SNTP 时间 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | HTTPS OTA 握手 0.5–2 s、下载 100 KB–2 MB 数秒到数十秒、擦除 4 KB 块 20–50 ms、重启切换 <2 s；失败回滚需一次重启 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART0 日志、USB 烧录口、分区表偏移 0x8000、nVS 0x9000（示例，按分区表 CSV）、供电 3.3 V 峰值余量 ≥500 mA | 按板级设计与数据手册检查 |
| 常用命令 | idf.py partition-table && idf.py partition-table-flash ; curl -I --max-time 10 https://ota.example/fw.bin ; openssl dgst -sha256 build/app.bin | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (4210) esp_https_ota: HTTP client perform failed, code=0xffff ; E (5100) esp_https_ota: Server certificate validation failed ; I (8200) esp_ota_ops: Written 1024/1024… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 8188 示例：帧长 36 B、CRC16=0x393C、RSSI -88 dBm、退避 8 s、输入约 1508 token/输出约 148 token（示例单价折算 USD 0.00063） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-ota；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D06-new-022 的版本、链接与复查周期 |

## 核验事实列表（D06-new-022）

- **事实 1：** TDD 顺序：先写失败测试（Red）→ 最小实现通过（Green）→ 在测试保护下重构（Refactor）。（D06-new-022）
- **事实 2：** 网络协议模块可纯函数化（构帧/解帧/校验和/状态机转移）在主机上测，再用少量硬件在环测集成。（D06-new-022）
- **事实 3：** 每次只让一个测试从红变绿，提交粒度小，便于 git bisect 与回滚。（D06-new-022）
- **事实 4：** 测试断言具体错误类型/错误码，而非仅断言抛异常，防止错误路径被吞。（D06-new-022）
- **事实 5：** 重构阶段保持测试不变且全绿；需要改测试说明行为变化需显式评审。（D06-new-022）
- **事实 6：** ESP-IDF OTA 需要 ota_0、ota_1 与 otadata 分区，otadata 保存当前启动分区与序列号，可通过 idf.py partition-table 查看。（D06-new-022）
- **事实 7：** ESP-IDF app 镜像头 magic 为 0xE9；esp_ota_end 会校验镜像并可能返回 ESP_ERR_OTA_VALIDATE_FAILED。（D06-new-022）
- **事实 8：** 启用 CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE 后，新固件首次启动处于 PENDING_VERIFY，必须调用 esp_ota_mark_app_valid_cancel_rollback 才算确认，否则重启回滚。（D06-new-022）
- **事实 9：** esp_ota_get_state_partition 可返回 ESP_OTA_IMG_NEW、PENDING_VERIFY、VALID、INVALID、ABORTED 或 UNDEFINED。（D06-new-022）
- **事实 10：** 种子 8188 示例：帧长 36 B、CRC16=0x393C、RSSI -88 dBm、退避 8 s、输入约 1508 token/输出约 148 token（示例单价折算 USD 0.00063）（D06-new-022）

## 对象拆解与边界：TDD 红绿重构循环模板：OTA…（D06-new-022）

D06-new-022 把「TDD 红绿重构循环模板：OTA 升级验证矩阵」当作可验证工程：对象无线 OTA 升级、签名与回滚，方法 TDD 红绿重构循环，预算口径种子 8188 示例：帧长 36 B、CRC16=0x393C、RSSI -88 dBm、退避 8 s、输入约 1508 token/输出约 148 token（示例单价折算 USD 0.00063）。（记录 S8188-1611/1） 如果 ESP-IDF OTA 升级文档的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明。（记录 S8188-1611/2）

复核清单第 D06-new-022 项：为待修缺陷写最小失败测试并确认失败原因正确（编号 S8188-1611）。现场核对项（D06-new-022）：TDD 顺序：先写失败测试（Red）→ 最小实现通过（Green）→ 在测试保护下重构（Refactor）。（D06-new-022），同时保留 S8188-1611 的原始输出。对 D06-new-022 的验收而言，每次只让一个测试从红变绿，提交粒度小，便于 git bisect 与回滚。（D06-new-022）；核对通过后登记 S8188-1611。

另一条可核验信息：测试断言具体错误类型/错误码，而非仅断言抛异常，防止错误路径被吞。（D06-new-022）；它决定无线 OTA 升级、签名与回滚的排错顺序与回退点（D06-new-022 / S8188-1611）（补充：见「TDD 红绿重构循环模板：OTA 升级验证矩阵」）。从无线 OTA 升级、签名与回滚的观测点出发，ESP-IDF OTA 需要 ota_0、ota_1 与 otadata 分区，otadata 保存当前启动分区与序列号，可通过 idf.py partition-table 查看。（D06-new-022）；D06-new-022 的复跑结果记入 S8188-1611。编号 S8188-1611（D06-new-022）的算例条件：CRC16=0x393C，帧长 36 B，信号 -88 dBm，重试退避 8 s，预算 1508+148 token（USD 0.00063）。

风险前置检查：先写实现后补测试导致测试只验证现状；红测试失败原因不对仍强行改绿；同时避免 OTA 分区大小小于新镜像或分区表未更新。两项都要写成失败注入或回归用例（补充：见「TDD 红绿重构循环模板：OTA 升级验证矩阵」）。（记录 S8188-1611/3） 遗留项须写清影响范围、临时绕过方式与到期复查日；D06-new-022 记录不得只留结论。（记录 S8188-1611/4）

具体到 D06-new-022：启用 CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE 后，新固件首次启动处于 PENDING_VERIFY，必须调用 esp_ota_mark_app_valid_cancel_rollback 才算确认，否则重启回滚。（D06-new-022）。从风险控制角度，种子 8188 示例：帧长 36 B、CRC16=0x393C、RSSI -88 dBm、退避 8 s、输入约 1508 token/输出约 148 token（示例单价折算 USD 0.00063）（D06-new-022）；在 D06-new-022 中把它写成失败注入或回归用例（S8188-1611）。工作底稿里应保留这一条：esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认；CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE（D06-new-022 / S8188-1611）（补充：见「TDD 红绿重构循环模板：OTA 升级验证矩阵」）。本页 S8188-1611 复算样例：0x393C（CRC16）、36 B 载荷、-88 dBm、8 s、1508/148 token、USD 0.00063，记录于 D06-new-022。

对「TDD 红绿重构循环模板：OTA 升级验证矩阵」而言（D06-new-022），最省时间的顺序是先核对 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…，再按 TDD 红绿重构循环执行并保留 `idf.py partition-table && idf.py partition-table-flash` 的原始输出。（记录 S8188-1611/5） 示例值核对行（D06-new-022 / S8188-1611）：36 B、CRC16=0x393C、-88 dBm、退避 8 s、token 1508/148、费用 USD 0.00063。完成后把本页 D06-new-022 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S8188-1611/6）

在 D06-new-022 的证据表中补一行：HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查（编号 S8188-1611）。针对 TDD 红绿重构循环的落地：典型故障现象：写到 99% 重启后仍运行旧版本；把 D06-new-022 的判定结果写入 S8188-1611。对 D06-new-022 而言，日志样例：E (4210) esp_https_ota: HTTP client perform failed, code=0xffff，这是后续判定与回归的依据（S8188-1611）。

## 交付要点（8 条）（D06-new-022）

1. **范围与完成定义。** 处理「TDD 红绿重构循环模板：OTA 升级验证矩阵」时先固定完成定义：以 `idf.py partition-table && idf.py partition-table-flash` 复跑并满足「TDD 顺序：先写失败测试（Red）→ 最小实现通过（Green）→ 在测试保护下重构（Refactor）。」，改动范围限定在无线 OTA 升级、签名与回滚，不顺手修改无关模块。记录 D06-new-022：对象无线 OTA 升级、签名与回滚，方法 TDD 红绿重构循环，验收命令 `idf.py partition-table && idf.py partition-table-flash`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 ota-update-tdd-red-green，来源锚点 ESP-IDF OTA 升级文档，算例/预算种子 8188 示例：帧长 36 B、CRC16=0x393C、RSSI -88 dBm、退避 8 s、输入约 1508 token/输出约 148 token（示例单价折算 USD 0.00063）。
3. **事实参数与口径。** 引用官方来源 ESP-IDF OTA 升级文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D06-new-022：ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…；寄存器/字段 esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D06-new-022：先执行 `idf.py partition-table && idf.py partition-table-flash` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D06-new-022）：TDD 顺序：先写失败测试（Red）→ 最小实现通过（Green）→ 在测试保护下重构（Refactor）。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D06-new-022）：先写实现后补测试导致测试只验证现状；红测试失败原因不对仍强行改绿；次级风险 OTA 分区大小小于新镜像或分区表未更新。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 8188 示例：帧长 36 B、CRC16=0x393C、RSSI -88 dBm、退避 8 s、输入约 1508 token/输出约 148 token（示例单价折算 USD 0.00063） 记录。边界记录（D06-new-022）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D06-new-022）：下次重跑 `idf.py partition-table && idf.py partition-table-flash`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D06-new-022）

以下命令按无线 OTA 升级、签名与回滚与 TDD 红绿重构循环的路径改写后执行，输出与版本需保存到证据目录（记录 D06-new-022）（补充：见「TDD 红绿重构循环模板：OTA 升级验证矩阵」）。

```bash
idf.py partition-table && idf.py partition-table-flash
curl -I --max-time 10 https://ota.example/fw.bin
openssl dgst -sha256 build/app.bin
python3 -m esptool --chip esp32s3 -p /dev/ttyUSB0 flash_id
pytest -q --maxfail=1
ctest --output-on-failure
# 证据保存与校验：种子 8188 示例：帧长 36 B、CRC16=0x393C、RSSI -88 dBm、退避 8 s、输入约 1508 token/输出约 148 token（示例单价折算 USD 0.00063）
sha256sum evidence_D06-new-022.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 表驱动用例骨架（D06-new-022）

```python
# 测试方法：TDD 红绿重构循环；对象：无线 OTA 升级、签名与回滚
CASES = [
    ("happy_path", "从 N-1 升到 N 后重启运行新版本且版本号正确", True),
    ("boundary_max", "断网/断电注入后设备仍能回滚启动", True),
    ("bad_input", "签名错误镜像被拒绝", False),
    ("weak_net", "断网 10 s → 可恢复", True),
]
for name, expected, ok in CASES:
    assert run_case(name) == ok, f"{name}: expected {expected}"
print(f"PASS {len(CASES)}/{len(CASES)}")
```

## 核对、判定与证据矩阵（D06-new-022）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「TDD 红绿重构循环模板：OTA 升级验证矩阵」核对：HTTP 404/超时 | URL 路径/版本号错误或服务器不可达 | curl -I + 抓包 443 | 返回 200 且 Content-Length 与镜像大小一致 |
| 检查维度 2 | 「TDD 红绿重构循环模板：OTA 升级验证矩阵」核对：证书校验失败 | 系统时间未同步或 CA 不匹配 | 串口时间日志 + openssl s_client | SNTP 已同步且证书链/主机名校验通过 |
| 检查维度 3 | 「TDD 红绿重构循环模板：OTA 升级验证矩阵」核对：写完后版本未变 | boot 分区未设置或 otadata 未更新 | esp_ota_get_boot_partition + 分区表 | set_boot_partition 后重启进入新分区 |
| 检查维度 4 | 「TDD 红绿重构循环模板：OTA 升级验证矩阵」核对：TDD 顺序：先写失败测试（Red）→ 最小实现通过（Green）→… | 是否满足「TDD 顺序：先写失败测试（Red）→ 最小实现通过（Green）→ 在测试保护下重构…」 | 命令 `idf.py partition-table && idf.py… | 通过 / 需复核（D06-new-022） |
| 检查维度 5 | 「TDD 红绿重构循环模板：OTA 升级验证矩阵」核对：网络协议模块可纯函数化（构帧/解帧/校验和/状态机转移）在主机上测… | 是否满足「网络协议模块可纯函数化（构帧/解帧/校验和/状态机转移）在主机上测，再用少量硬件在环测集成… | 命令 `idf.py partition-table && idf.py… | 通过 / 需复核（D06-new-022） |

## 资源与成本口径（D06-new-022）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1508 token / 输出约 148 token | 按示例单价折算 USD 0.00063；种子 8188 示例：帧长 36 B、CRC16=0x393C、RSSI -88 dBm、退避 8 s、输入约 1508 token/输出约 148 token（示例单价折算 USD 0.00063） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -88 dBm，帧长 36 B，CRC16=0x393C | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D06-new-022 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D06-new-022）

- **误区 1：** 把「先写实现后补测试导致测试只验证现状；红测试失败原因不对仍强行改绿」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D06-new-022）。纠正：OTA 分区大小小于新镜像或分区表未更新（记录 D06-new-022）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF OTA 升级文档的适用版本/章节需与无线 OTA 升级、签名与回滚匹配（D06-new-022）。纠正：HTTPS 服务器证书/时间校验失败（记录 D06-new-022）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 OTA 分区大小小于新镜像或分区表未更新，必须保留失败输出与 diff（D06-new-022）。纠正：写入后未调用 esp_ota_set_boot_partition 或未确认有效（记录 D06-new-022）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 8188 示例：帧长 36 B、CRC16=0x393C、RSSI -88 dBm、退避 8 s、输入约 1508 token/输出约 148 token（示例单价折算 USD 0.00063） 仅作口径说明，上板需仪器与环境记录（D06-new-022）。纠正：先写实现后补测试导致测试只验证现状；红测试失败原因不对仍强行改绿（记录 D06-new-022）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D06-new-022）。纠正：OTA 分区大小小于新镜像或分区表未更新（记录 D06-new-022）。

## 验收检查清单（D06-new-022）

- [ ] TDD 顺序：先写失败测试（Red）→ 最小实现通过（Green）→ 在测试保护下重构（Refactor）。（D06-new-022）
- [ ] 网络协议模块可纯函数化（构帧/解帧/校验和/状态机转移）在主机上测，再用少量硬件在环测集成。（D06-new-022）
- [ ] 从 N-1 升到 N 后重启运行新版本且版本号正确（D06-new-022）
- [ ] 断网/断电注入后设备仍能回滚启动（D06-new-022）
- [ ] 签名错误镜像被拒绝（D06-new-022）
- [ ] 连续 3 次升级-回滚 100% 可恢复（D06-new-022）
- [ ] 已保存 `idf.py partition-table && idf.py partition-table-flash` 的原始输出、退出码与版本/日期（2026-12-16）（D06-new-022）
- [ ] 已核对 ESP-IDF OTA 升级文档的适用版本/章节并标注来源（D06-new-022）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D06-new-022）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D06-new-022）

## 延伸阅读（D06-new-022）

- 配套深化页：[r05-deepen-022-ota-update-tdd-red-green-capture-perm.md](r05-deepen-022-ota-update-tdd-red-green-capture-perm.md)
- 同模块关联：[r05-014-mqtt-tls-integration-replay.md](r05-014-mqtt-tls-integration-replay.md)
- 跨模块阅读 D09：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D08）：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 跨模块入口（D11）：[r05-001-local-vs-cloud-protocol.md](../d11-model-selection/r05-001-local-vs-cloud-protocol.md)

## 来源与核验日期（D06-new-022）

以下来源用于「TDD 红绿重构循环模板：OTA 升级验证矩阵」 口径核对（记录 D06-new-022），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF OTA 升级文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-022）
- ESP-IDF 分区表文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-022）
- ESP-IDF Secure Boot v2 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-022）
- ESP-IDF esp_http_client 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-022）
- ESP-IDF 系统时间文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-022）
- RFC 9110 HTTP 语义：[https://www.rfc-editor.org/rfc/rfc9110.html](https://www.rfc-editor.org/rfc/rfc9110.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-022）

---

**上一篇**：[无线 OTA 升级、签名与回滚边界值与等价类测试：测试设计](./r05-021-ota-update-boundary-equivalence.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[无线 OTA 升级、签名与回滚的属性测试与变异测试实战](./r05-023-ota-update-property-mutation.md)
