---
category: reference
description: 看门狗复位与 OTA 时序的OTA API 与镜像头表：面向 RF-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-07-055）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册（核验日期 2026-12-17）
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-07
- 存储文件系统OTA
- topic/ota
- ota
- platform/bench
- new
title: 看门狗复位与 OTA 时序：OTA API 与镜像头表（回滚）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 看门狗复位与 OTA 时序：OTA API 与镜像头表（回滚）

> 阅读提示：R07-RF-07-055 属于 参考速查 · RF-07「时序与数据手册阅读：SPI Flash 指令/时序、SDIO、写周期、擦除时间与掉电时序」，聚焦 分区表、Bootloader 与 OTA，资料口径 2026-12-17。

R07-RF-07-055 索引：ota-api-header-table；OTA API 与镜像头表；回滚；看门狗复位与 OTA 时序；tb_timebase；tb_scope_bw；export_csv；capture_power_loss；CH2/SCK；ext_trig；trigger_missed；60d22895186c；校验 c1504e5343684d82f30d618f；指纹 3fe02009222feaf93552df8b。 0xc1504e5343684d82f30d618f 0x3fe02009222feaf93552df8b 0x60d22895186c 0xc1504e53436860d228。

## 知识点 1：看门狗复位与 OTA 时序：回滚场景下的OTA API 与镜像头表结论（R07-RF-07-055）

R07-RF-07-055 处理 看门狗复位与 OTA 时序 的 OTA API 与镜像头表 时，把判据落到 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，所有读数保存原始 CSV 与截图。把 看门狗复位与 OTA 时序 用于 回滚 场景前，R07-RF-07-055 先界定边界：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，且 IWDG 超时 4 s，OTA 下载 30 s 期间喂狗，安装 200 ms 暂停喂狗前完成，启动确认 30 s 内写标志。

- 记录号：R07-RF-07-055；对象：看门狗复位与 OTA 时序（RF-07 / 分区表、Bootloader 与 OTA）。
- 关键约束：IWDG 超时 4 s，OTA 下载 30 s 期间喂狗，安装 200 ms 暂停喂狗前完成，启动确认 30 s 内写标志。
- 目标模式：回滚；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH2/SCK 波形、tb_timebase 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-RF-07-055）。

- R07-RF-07-055 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 看门狗复位与 OTA 时序（RF-07）：IWDG 超时 4 s，OTA 下载 30 s 期间喂狗，安装 200 ms 暂停喂狗前完成，启动确认 30 s 内写标志 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.009766 MB/s 约 30 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | tb_timebase 与 tb_scope_bw；接口调用 export_csv / capture_power_loss |
| F4 引脚/通道 | CH2/SCK；中断/事件 ext_trig |
| F5 异常与边界 | trigger_missed；probe_ground_loop |
| F6 公式/判据 | 镜像 300 KB÷0.009766 MB/s≈30 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-RF-07-055 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从tb_timebase看看门狗复位与 OTA 时序的OTA API 与镜像头表（R07-RF-07-055）

就 看门狗复位与 OTA 时序 的 OTA API 与镜像头表 而言，R07-RF-07-055，把 IWDG 超时 4 s，OTA 下载 30 s 期间喂狗，安装 200 ms 暂停喂狗前完成，启动确认 30 s 内写标志 映射到块设备接口，这样能解释 trigger_missed 的出现条件。看门狗复位与 OTA 时序 的 OTA API 与镜像头表 在 R07-RF-07-055 里，依据 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 手册核对位域与复位值，与下方平台参数速查表交叉核对。

- 平台事实（R07-RF-07-055）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-RF-07-055）：看门狗复位与 OTA 时序 须同时核对 CH2/SCK、tb_timebase 与 tb_scope_bw 的读回条件。
- 公式展开（R07-RF-07-055）：镜像 300 KB÷0.009766 MB/s≈30 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-RF-07-055 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-07-055 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-RF-07-055） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.009766 MB/s 约 30 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 看门狗复位与 OTA 时序 数据手册为准 |

- R07-RF-07-055 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-RF-07-055） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.009766 MB/s 约 30 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 3：看门狗复位与 OTA 时序与相邻存储方案对照（R07-RF-07-055）

在 R07-RF-07-055 中，看门狗复位与 OTA 时序 的 OTA API 与镜像头表，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。R07-RF-07-055 针对 看门狗复位与 OTA 时序 的 OTA API 与镜像头表，对齐两端的块大小、擦除粒度与启动模式，避免只凭典型值做选型结论。

- R07-RF-07-055 的跨平台与替代方案对照：

| 对照维度（R07-RF-07-055） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + export_csv + CH2/SCK | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_timebase、ext_trig 与 capture_power_loss 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-07-055 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 export_csv 与 trigger_missed。

- 兼容提醒（R07-RF-07-055）：核对 CH2/SCK 复用、tb_timebase/tb_scope_bw 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 4：看门狗复位与 OTA 时序接线、配置与代码（R07-RF-07-055）

R07-RF-07-055 面向 看门狗复位与 OTA 时序 的 OTA API 与镜像头表，检查 CH2/SCK 复用与 5.0 V 供电后接入介质，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与预期一致。复现步骤里 R07-RF-07-055 固定使用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R07-RF-07-055）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-RF-07-055 的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 CH2/SCK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_timebase、tb_scope_bw，调用 export_csv 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 CH2/SCK 波形或日志与 capture_power_loss 输出，按 R07-RF-07-055 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 trigger_missed 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R07-RF-07-055）。

- 主代码示例（R07-RF-07-055，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-RF-07-055 | 看门狗复位与 OTA 时序 | OTA API 与镜像头表 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_timebase reg2=tb_scope_bw pin=CH2/SCK irq=ext_trig；export_csv / capture_power_loss
echo "case=R07-RF-07-055 bench topic=ota cap_kb=300 page_b=4096 block_b=4096"
python3 - <<'PY'
print("R07-RF-07-055", "pin", "CH2/SCK", "metric", "300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次")
print("errors", "trigger_missed", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R07-RF-07-055，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-07-055 台架/跟踪检查：看门狗复位与 OTA 时序 / OTA API 与镜像头表
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；tb_timebase 读回与写入一致，CH2/SCK 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、trigger_missed 与 probe_ground_loop，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.009766 MB/s 约 30 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-RF-07-055 batch=RF-07 topic=ota pin=CH2/SCK irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 案例 R07-RF-07-055：回滚 验证中 看门狗复位与 OTA 时序 触发“trigger_missed”；现场先量 5.0 V 与 CH2/SCK，再用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 观察 ext_trig 与日志，读回 tb_timebase 发现配置位未生效，修正后恢复 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 知识点 5：交付前检查：看门狗复位与 OTA 时序的OTA API 与镜像头表（R07-RF-07-055）

对 看门狗复位与 OTA 时序 的 OTA API 与镜像头表，R07-RF-07-055，归档固件版本、配置表与仪器序列号，所有未解释日志在签核前清零。对 看门狗复位与 OTA 时序 的 OTA API 与镜像头表，R07-RF-07-055，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-RF-07-055 交付前逐项勾选：
- [ ] 确认 看门狗复位与 OTA 时序 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-RF-07-055 已归档。
- [ ] 核对 R07-RF-07-055 的 CH2/SCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_timebase 与 tb_scope_bw，确认 export_csv 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-07-055 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 回滚 边界测试：5.0 V 拉偏、满盘/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R07-RF-07-055 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-07-055 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-07-055）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 看门狗复位与 OTA 时序 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：看门狗复位与 OTA 时序的OTA API 与镜像头表边界与恢复（R07-RF-07-055）

就 看门狗复位与 OTA 时序 的 OTA API 与镜像头表 而言，R07-RF-07-055，按供电、引脚、寄存器、事件逐层排除，将结论补进本页故障树。看门狗复位与 OTA 时序 的 OTA API 与镜像头表 在 R07-RF-07-055 里，注入 probe_ground_loop 检查保护与恢复动作，避免反复复位掩盖根因。

- R07-RF-07-055 的故障与错误索引：

| 症状/错误线索（R07-RF-07-055） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH2/SCK 复用、供电未起、tb_timebase 未使能 | 读回 tb_timebase 与 tb_scope_bw，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 页边界/写保护/超时配置或介质错误 | 查 ext_trig 事件计数、CH2/SCK 波形与 export_csv 返回值 | 修正配置、擦除对齐或超时 |
| probe_ground_loop | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-07-055 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 trigger_missed / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-07-055）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 trigger_missed 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 7：看门狗复位与 OTA 时序的OTA API 与镜像头表：期望值、容差与读数（R07-RF-07-055）

对 看门狗复位与 OTA 时序 的读写测试，R07-RF-07-055 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。测量 看门狗复位与 OTA 时序 的 OTA API 与镜像头表 前，R07-RF-07-055 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R07-RF-07-055 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-RF-07-055） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.009766 MB/s 约 30.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | trigger_missed | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-RF-07-055 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH2/SCK 与 tb_scope_bw。

## 交叉链接（R07-RF-07-055）

> 以下链接把 R07-RF-07-055 中的 看门狗复位与 OTA 时序 与 OTA API 与镜像头表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [USB 转 SATA/NVMe 桥接：存储写入/擦除功耗与热（高速）](/docs/hardware/r07-hw07-external-usb-storage/060-sdcard-07-15-storage-write-power-thermal)（硬件开发 · HW-07）
- [Rust embedded-fs/FAT 文件系统：Flash 驱动：JEDEC ID/擦写/校验（回滚）](/docs/software/r07-sw02-rust-storage/061-filesystem-14-03-flash-driver-jedec)（软件编程 · SW-02）
- [硬件路线检查表与评审：学习目标与先修评估](/docs/course/r07-cr05-hardware-storage-roadmap/043-spi-flash-11-01-storage-goals-prereq)（课程路线 · CR-05）
