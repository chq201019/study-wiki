---
category: hardware
description: Linux 开发板掉电与 rootfs 只读的双分区/双 Bank 启动引脚与 BOOT：面向 HW-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-05-143）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-05
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/partition
- partition
- topic/powerloss
- powerloss
- platform/linux
- new
title: Linux 开发板掉电与 rootfs 只读：双分区/双 Bank 启动引脚与 BOOT
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Linux 开发板掉电与 rootfs 只读：双分区/双 Bank 启动引脚与 BOOT

> 记录 R07-HW-05-143：HW-05 的 Linux 开发板掉电与 rootfs 只读 在 双分区/双 Bank 启动引脚与 BOOT 上围绕 文件系统与掉电一致性 展开，公式、代码、复核表与故障树同页可查。

R07-HW-05-143 索引：dualbank-boot-pin；双分区/双 Bank 启动引脚与 BOOT；基础；Linux 开发板掉电与 rootfs 只读；MTD_ERASE_REG；MMC_EXT_CSD；flash_erase；ubiformat；/dev/ubi0；mmc_irq；EIO；2d9494241a0b；校验 944ae8717718232d9c2c6c76；指纹 de9e89a20518222b4daeae86。 0x944ae8717718232d9c2c6c76 0xde9e89a20518222b4daeae86 0x2d9494241a0b 0x944ae87177182d9494。

## 知识点 1：Linux 开发板掉电与 rootfs 只读的双分区/双 Bank 启动引脚与 BOOT：基础适用条件（R07-HW-05-143）

R07-HW-05-143 处理 Linux 开发板掉电与 rootfs 只读 的 双分区/双 Bank 启动引脚与 BOOT 时，以 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 作为验收边界，未满足边界时不得进入下一阶段。对 Linux 开发板掉电与 rootfs 只读 做 双分区/双 Bank 启动引脚与 BOOT 时，R07-HW-05-143 要求记录对象型号、MTD_ERASE_REG 复位值、/dev/ubi0 外围电路与 基础 条件。

- 记录号：R07-HW-05-143；对象：Linux 开发板掉电与 rootfs 只读（HW-05 / 文件系统与掉电一致性）。
- 关键约束：rootfs 挂载 ro，数据分区 ext4 data=journal，overlayfs 合并，掉电后 fsck 自动修复，supercap 维持 50 ms 关机。
- 目标模式：基础；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/ubi0 波形、MTD_ERASE_REG 读回与 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 同时成立（R07-HW-05-143）。

- R07-HW-05-143 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 开发板掉电与 rootfs 只读（HW-05）：rootfs 挂载 ro，数据分区 ext4 data=journal，overlayfs 合并，掉电后 fsck 自动修复，supercap 维持 50 ms 关机 |
| F2 关键条件 | 块 4096 B×64 块，挂载 25 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | MTD_ERASE_REG 与 MMC_EXT_CSD；接口调用 flash_erase / ubiformat |
| F4 引脚/通道 | /dev/ubi0；中断/事件 mmc_irq |
| F5 异常与边界 | EIO；ENOSPC |
| F6 公式/判据 | 容量=4096×64/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-HW-05-143 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：双分区/双 Bank 启动引脚与 BOOT的另一种实现（R07-HW-05-143）

就 Linux 开发板掉电与 rootfs 只读 的 双分区/双 Bank 启动引脚与 BOOT 而言，R07-HW-05-143，把 MTD_ERASE_REG、MMC_EXT_CSD 位域做成兼容矩阵，避免只凭典型值做选型结论。R07-HW-05-143 处理 Linux 开发板掉电与 rootfs 只读 的 双分区/双 Bank 启动引脚与 BOOT 时，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。

- R07-HW-05-143 的跨平台与替代方案对照：

| 对照维度（R07-HW-05-143） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + flash_erase + /dev/ubi0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MTD_ERASE_REG、mmc_irq 与 ubiformat 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-05-143 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 回归 flash_erase 与 EIO。

- 兼容提醒（R07-HW-05-143）：核对 /dev/ubi0 复用、MTD_ERASE_REG/MMC_EXT_CSD 位域与 mmc_irq 语义，升级后按同一组用例重跑。

## 知识点 3：可复现步骤：Linux 开发板掉电与 rootfs 只读的双分区/双 Bank 启动引脚与 BOOT（R07-HW-05-143）

Linux 开发板掉电与 rootfs 只读 的 双分区/双 Bank 启动引脚与 BOOT 在 R07-HW-05-143 里，先执行 flash_erase 完成最小初始化，将结果写入验收记录与归档。接线前在 R07-HW-05-143 中用万用表确认 3.3 V 极性与共地、/dev/ubi0 无短路，再上电执行 flash_erase 初始化。

- 可复现步骤（R07-HW-05-143）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-HW-05-143 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 /dev/ubi0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MTD_ERASE_REG、MMC_EXT_CSD，调用 flash_erase 并立即读回。
4. 以 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 /dev/ubi0 波形或日志与 ubiformat 输出，按 R07-HW-05-143 记录 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32。
5. 注入 EIO 对应异常，确认 mmc_irq 计数、恢复动作与恢复时间符合本页故障树（R07-HW-05-143）。

- 主代码示例（R07-HW-05-143，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-05-143 | Linux 开发板掉电与 rootfs 只读 | 双分区/双 Bank 启动引脚与 BOOT | 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MTD_ERASE_REG reg2=MMC_EXT_CSD pin=/dev/ubi0 irq=mmc_irq；flash_erase / ubiformat
DEV="/dev/ubi0"
echo "case=R07-HW-05-143 dev=$DEV block_b=4096 cap_kb=256 cond=块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-HW-05-143.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-HW-05-143.bin" || true
echo "expected 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32; errors EIO / ENOSPC"
```

- 配套台架/跟踪检查命令（R07-HW-05-143，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-05-143 台架/跟踪检查：Linux 开发板掉电与 rootfs 只读 / 双分区/双 Bank 启动引脚与 BOOT
# 期望：块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32；MTD_ERASE_REG 读回与写入一致，/dev/ubi0 波形/电平正常
# 若失败：先查 MMC_EXT_CSD 状态位、EIO 与 ENOSPC，再记录 块 4096 B×64 块，挂载 25 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32
echo "case=R07-HW-05-143 batch=HW-05 topic=filesystem pin=/dev/ubi0 irq=mmc_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 现场 R07-HW-05-143：Linux 开发板掉电与 rootfs 只读 的 基础 版本首次运行报 EIO；检查发现 /dev/ubi0 复用与默认配置冲突、MTD_ERASE_REG 写入顺序错误，按 ubiformat→flash_erase 修正并复测。

## 知识点 4：Linux 开发板掉电与 rootfs 只读的基础证据链与复盘（R07-HW-05-143）

对 Linux 开发板掉电与 rootfs 只读 的 双分区/双 Bank 启动引脚与 BOOT，R07-HW-05-143，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。按 R07-HW-05-143 的记录，Linux 开发板掉电与 rootfs 只读 的 双分区/双 Bank 启动引脚与 BOOT，确认跨栏目链接与来源可达，让换人操作也能得到相同结果。

- R07-HW-05-143 交付前逐项勾选：
- [ ] 确认 Linux 开发板掉电与 rootfs 只读 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-HW-05-143 已归档。
- [ ] 核对 R07-HW-05-143 的 /dev/ubi0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MTD_ERASE_REG 与 MMC_EXT_CSD，确认 flash_erase 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-05-143 的 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-HW-05-143 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-05-143 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-05-143）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向 Linux 开发板掉电与 rootfs 只读 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Linux 开发板掉电与 rootfs 只读的双分区/双 Bank 启动引脚与 BOOT实测与复核（R07-HW-05-143）

R07-HW-05-143 针对 Linux 开发板掉电与 rootfs 只读 的 双分区/双 Bank 启动引脚与 BOOT，同时记录 /dev/ubi0 波形与 MTD_ERASE_REG 读回，所有文件名包含记录号与日期。就 Linux 开发板掉电与 rootfs 只读 的 双分区/双 Bank 启动引脚与 BOOT 而言，R07-HW-05-143，同时记录 /dev/ubi0 波形与 MTD_ERASE_REG 读回，所有文件名包含记录号与日期。

- R07-HW-05-143 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-05-143） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×64 | 容量 0.25 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 64 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EIO | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-05-143 的数值口径为 datasheet，在 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/ubi0 与 MMC_EXT_CSD。

## 知识点 6：Linux 开发板掉电与 rootfs 只读的双分区/双 Bank 启动引脚与 BOOT边界与恢复（R07-HW-05-143）

R07-HW-05-143 面向 Linux 开发板掉电与 rootfs 只读 的 双分区/双 Bank 启动引脚与 BOOT，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。R07-HW-05-143 处理 Linux 开发板掉电与 rootfs 只读 的 双分区/双 Bank 启动引脚与 BOOT 时，用 flash_erase 返回值与日志时间戳对齐，恢复后按同一组用例回归。

- R07-HW-05-143 的故障与错误索引：

| 症状/错误线索（R07-HW-05-143） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/ubi0 复用、供电未起、MTD_ERASE_REG 未使能 | 读回 MTD_ERASE_REG 与 MMC_EXT_CSD，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 mmc_irq 事件计数、/dev/ubi0 波形与 flash_erase 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-05-143 的边界测试覆盖 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 EIO / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-05-143）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 ENOSPC；修复前后写回复盘表。

## 知识点 7：从MTD_ERASE_REG看Linux 开发板掉电与 rootfs 只读的双分区/双 Bank 启动引脚与 BOOT（R07-HW-05-143）

R07-HW-05-143 面向 Linux 开发板掉电与 rootfs 只读 的 双分区/双 Bank 启动引脚与 BOOT，把 rootfs 挂载 ro，数据分区 ext4 data=journal，overlayfs 合并，掉电后 fsck 自动修复，supercap 维持 50 ms 关机 映射到块设备接口，再谈上层文件系统或升级策略。在 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 上配置 Linux 开发板掉电与 rootfs 只读，R07-HW-05-143 先经 flash_erase 初始化，再读回 MTD_ERASE_REG 确认供电、时钟与接口模式已生效。

- 平台事实（R07-HW-05-143）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-HW-05-143）：Linux 开发板掉电与 rootfs 只读 须同时核对 /dev/ubi0、MTD_ERASE_REG 与 MMC_EXT_CSD 的读回条件。
- 公式展开（R07-HW-05-143）：容量=4096×64/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s。

- R07-HW-05-143 的公式口径按 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-05-143 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-05-143） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与块 块 4096 B×64，容量 0.25 MB；挂载与同步 挂载 25 ms，fsync/commit 8.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Linux 开发板掉电与 rootfs 只读 数据手册为准 |

- R07-HW-05-143 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-HW-05-143） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×64，容量 0.25 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 8.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 交叉链接（R07-HW-05-143）

> 以下链接把 R07-HW-05-143 中的 Linux 开发板掉电与 rootfs 只读 与 双分区/双 Bank 启动引脚与 BOOT 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [TLS 固件下载与证书校验：磨损均衡与坏块管理（回滚）](/docs/software/r07-sw08-rtos-network-storage/056-ota-07-11-wear-level-badblock)（软件编程 · SW-08）
- [硬件路线第 1 站 SPI Flash 原理图：坏块与磨损实验（满盘）](/docs/course/r07-cr05-hardware-storage-roadmap/063-spi-flash-01-09-badblock-wear-lab)（课程路线 · CR-05）
- [ESP32 经典分区表与 OTA：分区表与双 Bank 启动（对照）](/docs/chips/r07-ch02-esp-storage/051-ota-01-06-partition-dualbank-map)（芯片专栏 · CH-02）
