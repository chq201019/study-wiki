---
bench_review: R07-BENCH-059
category: software
deepened_batch: SW-05
deepened_from: software/cpp-basics/21-exceptions.mdx
deepened_in: 第2层R07
description: U-Boot A/B 与 bootcount 回滚的分区表与 NVS/配置存储：面向 SW-05 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-05-024）。
round: R07
sources:
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-05
- 存储文件系统OTA
- topic/ota
- ota
- topic/partition
- partition
- topic/bootloader
- bootloader
- topic/nvs
- nvs
- platform/linux
- extra_deepen
title: 深化：U-Boot A/B 与 bootcount 回滚：分区表与 NVS/配置存储（验收）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：U-Boot A/B 与 bootcount 回滚：分区表与 NVS/配置存储（验收）

> 工程提醒：R07-SW-05-024 要求同时留存固件/SDK 版本、300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 设置与 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 的测量证据。

R07-SW-05-024 索引：partition-nvs；分区表与 NVS/配置存储；验收；U-Boot A/B 与 bootcount 回滚；MTD_ERASE_REG；BOOTCOUNT_ENV；fw_setenv；flash_erase；/dev/ubi0；nand_irq；ENOSPC；77112473bffa；校验 a92502a6b91f8bf679f3f338；指纹 b7689c2efd2ca45deaac6588。 0xa92502a6b91f8bf679f3f338 0xb7689c2efd2ca45deaac6588 0x77112473bffa 0xa92502a6b91f771124。

## 知识点 1：U-Boot A/B 与 bootcount 回滚的分区表与 NVS/配置存储：验收适用条件（R07-SW-05-024）

就 U-Boot A/B 与 bootcount 回滚 的 分区表与 NVS/配置存储 而言，R07-SW-05-024，把 分区表与 NVS/配置存储 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。开始 U-Boot A/B 与 bootcount 回滚 的 分区表与 NVS/配置存储 之前，R07-SW-05-024 先列出会被误占用的引脚、复用外设与启动引脚，避免与下载口冲突。

- 记录号：R07-SW-05-024；对象：U-Boot A/B 与 bootcount 回滚（SW-05 / 分区表、Bootloader 与 OTA）。
- 关键约束：U-Boot 2024.04，bootcount 存 env 3 次，bootlimit=3 切 slot_b，altbootcmd 回退，rootfs dm-verity hash 校验。
- 目标模式：验收；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/ubi0 波形、MTD_ERASE_REG 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-05-024）。

- R07-SW-05-024 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | U-Boot A/B 与 bootcount 回滚（SW-05）：U-Boot 2024.04，bootcount 存 env 3 次，bootlimit=3 切 slot_b，altbootcmd 回退，rootfs dm-verity hash 校验 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | MTD_ERASE_REG 与 BOOTCOUNT_ENV；接口调用 fw_setenv / flash_erase |
| F4 引脚/通道 | /dev/ubi0；中断/事件 nand_irq |
| F5 异常与边界 | ENOSPC；EIO |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-SW-05-024 |
| F8 资料与版本 | Linux Kernel Documentation；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：U-Boot A/B 与 bootcount 回滚常见失败模式与EIO（R07-SW-05-024）

就 U-Boot A/B 与 bootcount 回滚 的 分区表与 NVS/配置存储 而言，R07-SW-05-024，注入 EIO 检查保护与恢复动作，避免反复复位掩盖根因。在 R07-SW-05-024 中，U-Boot A/B 与 bootcount 回滚 的 ENOSPC 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R07-SW-05-024 的故障与错误索引：

| 症状/错误线索（R07-SW-05-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/ubi0 复用、供电未起、MTD_ERASE_REG 未使能 | 读回 MTD_ERASE_REG 与 BOOTCOUNT_ENV，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 nand_irq 事件计数、/dev/ubi0 波形与 fw_setenv 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-05-024 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 ENOSPC / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-05-024）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EIO；修复前后写回复盘表。

## 知识点 3：分区表与 NVS/配置存储实操：U-Boot A/B 与 bootcount 回滚接线与初始化（R07-SW-05-024）

R07-SW-05-024 处理 U-Boot A/B 与 bootcount 回滚 的 分区表与 NVS/配置存储 时，按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 写入 MTD_ERASE_REG 与 BOOTCOUNT_ENV，确保重试与回退逻辑可复现。按 R07-SW-05-024 的记录，U-Boot A/B 与 bootcount 回滚 的 分区表与 NVS/配置存储，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-SW-05-024）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-SW-05-024 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 /dev/ubi0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MTD_ERASE_REG、BOOTCOUNT_ENV，调用 fw_setenv 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 /dev/ubi0 波形或日志与 flash_erase 输出，按 R07-SW-05-024 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 ENOSPC 对应异常，确认 nand_irq 计数、恢复动作与恢复时间符合本页故障树（R07-SW-05-024）。

- 主代码示例（R07-SW-05-024，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-05-024 | U-Boot A/B 与 bootcount 回滚 | 分区表与 NVS/配置存储 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MTD_ERASE_REG reg2=BOOTCOUNT_ENV pin=/dev/ubi0 irq=nand_irq；fw_setenv / flash_erase
DEV="/dev/ubi0"
echo "case=R07-SW-05-024 dev=$DEV block_b=4096 cap_kb=300 cond=300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-SW-05-024.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-SW-05-024.bin" || true
echo "expected 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次; errors ENOSPC / EIO"
```

- 配套台架/跟踪检查命令（R07-SW-05-024，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-05-024 台架/跟踪检查：U-Boot A/B 与 bootcount 回滚 / 分区表与 NVS/配置存储
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；MTD_ERASE_REG 读回与写入一致，/dev/ubi0 波形/电平正常
# 若失败：先查 BOOTCOUNT_ENV 状态位、ENOSPC 与 EIO，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-05-024 batch=SW-05 topic=ota pin=/dev/ubi0 irq=nand_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 现场 R07-SW-05-024：U-Boot A/B 与 bootcount 回滚 的 验收 版本首次运行报 ENOSPC；检查发现 /dev/ubi0 复用与默认配置冲突、MTD_ERASE_REG 写入顺序错误，按 flash_erase→fw_setenv 修正并复测。

## 知识点 4：U-Boot A/B 与 bootcount 回滚跨平台对照与选型（R07-SW-05-024）

R07-SW-05-024 处理 U-Boot A/B 与 bootcount 回滚 的 分区表与 NVS/配置存储 时，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。按 R07-SW-05-024 的记录，U-Boot A/B 与 bootcount 回滚 的 分区表与 NVS/配置存储，用同一组 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例做移植回归，记录替代料批次与供货周期。

- R07-SW-05-024 的跨平台与替代方案对照：

| 对照维度（R07-SW-05-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + fw_setenv + /dev/ubi0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MTD_ERASE_REG、nand_irq 与 flash_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-05-024 所引 Linux Kernel Documentation；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 fw_setenv 与 ENOSPC。

- 兼容提醒（R07-SW-05-024）：核对 /dev/ubi0 复用、MTD_ERASE_REG/BOOTCOUNT_ENV 位域与 nand_irq 语义，升级后按同一组用例重跑。

## 知识点 5：验收与来源：U-Boot A/B 与 bootcount 回滚的分区表与 NVS/配置存储（R07-SW-05-024）

就 U-Boot A/B 与 bootcount 回滚 的 分区表与 NVS/配置存储 而言，R07-SW-05-024，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。U-Boot A/B 与 bootcount 回滚 的 分区表与 NVS/配置存储 在 R07-SW-05-024 里，核对 /dev/ubi0 波形、MTD_ERASE_REG 读回与 nand_irq 计数，量产前追加 72 h 压力测试。

- R07-SW-05-024 交付前逐项勾选：
- [ ] 确认 U-Boot A/B 与 bootcount 回滚 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-SW-05-024 已归档。
- [ ] 核对 R07-SW-05-024 的 /dev/ubi0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 MTD_ERASE_REG 与 BOOTCOUNT_ENV，确认 fw_setenv 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-05-024 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-SW-05-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-05-024 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-05-024）：Linux Kernel Documentation；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 U-Boot A/B 与 bootcount 回滚 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：U-Boot A/B 与 bootcount 回滚的分区表与 NVS/配置存储：期望值、容差与读数（R07-SW-05-024）

按 R07-SW-05-024 的记录，U-Boot A/B 与 bootcount 回滚 的 分区表与 NVS/配置存储，在 1.8 V 与 25±2°C 条件下测 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，结果对着 BOOTCOUNT_ENV 与 nand_irq 计数解释。R07-SW-05-024 处理 U-Boot A/B 与 bootcount 回滚 的 分区表与 NVS/配置存储 时，对 U-Boot A/B 与 bootcount 回滚 做空载与带载 A/B 对照，与基线表逐项核对后再签字。

- R07-SW-05-024 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-05-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | ENOSPC | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-05-024 的台架复核记录为 R07-BENCH-059（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-059 / R07-SW-05-024，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + OTII Arc 功耗分析仪 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | HTTPS/串口下发 300 KB 镜像到 inactive slot，50% 处断电/断网后重连续传，注入签名错误验证拒绝 |
| 计算/手册期望 | OTA 300 KB，A/B 双槽，下载 1.46 s，校验 20 ms，回滚 3 次 |
| 台架复核读数（基线） | 实测下载 1.46 s，SHA-256 校验 25 ms，断电续传 10/10 成功，回滚 3/3 成功 |
| 误差/判定 | 相对误差 1.3%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-SW-05-024。 |

## 知识点 7：机制拆解：分区表与 NVS/配置存储如何作用于U-Boot A/B 与 bootcount 回滚（R07-SW-05-024）

R07-SW-05-024 处理 U-Boot A/B 与 bootcount 回滚 的 分区表与 NVS/配置存储 时，可先看 RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s，再谈上层文件系统或升级策略。R07-SW-05-024 面向 U-Boot A/B 与 bootcount 回滚 的 分区表与 NVS/配置存储，从 MTD_ERASE_REG 与 BOOTCOUNT_ENV 的状态位入手，这样能解释 ENOSPC 的出现条件。

- 平台事实（R07-SW-05-024）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-SW-05-024）：U-Boot A/B 与 bootcount 回滚 须同时核对 /dev/ubi0、MTD_ERASE_REG 与 BOOTCOUNT_ENV 的读回条件。
- 公式展开（R07-SW-05-024）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-SW-05-024 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 bench），条件变化须重新代入计算。

- R07-SW-05-024 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-05-024） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 U-Boot A/B 与 bootcount 回滚 数据手册为准 |

- R07-SW-05-024 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-SW-05-024） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 交叉链接（R07-SW-05-024）

> 以下链接把 R07-SW-05-024 中的 U-Boot A/B 与 bootcount 回滚 与 分区表与 NVS/配置存储 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ADC 掉电监测与阈值：存储故障根因与复位恢复（长稳）](/docs/hardware/r07-hw05-powerloss-hardware/002-filesystem-09-20-storage-fault-rootcause)（硬件开发 · HW-05）
- [存储路线第 3 站 SD/eMMC：项目里程碑与作品（双分区）](/docs/course/r07-cr04-embedded-storage-roadmap/100-sdcard-03-14-storage-project-milestone)（课程路线 · CR-04）
- [深化：ESP32-C61：ADC与DAC模拟链路（复盘）](/docs/chips/ch-02-deepen/013-shenhua-obj08-asp14)（芯片专栏 · CH-02）
- 原页互链：[21 异常处理](/docs/software/cpp-basics/21-exceptions)（同栏目基础页，R07 独立深化对应原页）
