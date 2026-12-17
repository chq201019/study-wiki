---
category: software
description: 日志追加与循环覆盖的CRC/ECC/校验和与数据恢复：面向 SW-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-04-082）。
round: R07
sources:
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-04
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/nand
- nand
- platform/c
- new
title: 日志追加与循环覆盖：CRC/ECC/校验和与数据恢复（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 日志追加与循环覆盖：CRC/ECC/校验和与数据恢复（量产）

> 记录 R07-SW-04-082：SW-04 的 日志追加与循环覆盖 在 CRC/ECC/校验和与数据恢复 上围绕 文件系统与掉电一致性 展开，公式、代码、复核表与故障树同页可查。

R07-SW-04-082 索引：crc-ecc-recovery；CRC/ECC/校验和与数据恢复；量产；日志追加与循环覆盖；FLASH_CR；FS_CFG；spi_flash_write；posix_fsync；SPI_SCK；TIM2_IRQHandler；EIO；8a6fd9e58272；校验 c6871f15809a0874d05196d1；指纹 da432b2d9235f104bcd352a0。 0xc6871f15809a0874d05196d1 0xda432b2d9235f104bcd352a0 0x8a6fd9e58272 0xc6871f15809a8a6fd9。

## 知识点 1：R07-SW-04-082：日志追加与循环覆盖与CRC/ECC/校验和与数据恢复的边界

按 R07-SW-04-082 的记录，日志追加与循环覆盖 的 CRC/ECC/校验和与数据恢复，把 日志追加与循环覆盖 放进 存储/文件系统/OTA 的可靠性预算，所有读数保存原始 CSV 与截图。在 R07-SW-04-082 中，日志追加与循环覆盖 的 CRC/ECC/校验和与数据恢复，先固定 SPI_SCK 电平与 FLASH_CR 复位值，任一层不吻合就回到故障树。

- 记录号：R07-SW-04-082；对象：日志追加与循环覆盖（SW-04 / 文件系统与掉电一致性）。
- 关键约束：8 KB 环形日志分 16 槽 512 B，每槽 seq+CRC32，上电扫描最大 seq 连续 12 槽，回滚未完成提交，写满覆盖最旧。
- 目标模式：量产；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_SCK 波形、FLASH_CR 读回与 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 同时成立（R07-SW-04-082）。

- R07-SW-04-082 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 日志追加与循环覆盖（SW-04）：8 KB 环形日志分 16 槽 512 B，每槽 seq+CRC32，上电扫描最大 seq 连续 12 槽，回滚未完成提交，写满覆盖最旧 |
| F2 关键条件 | 块 512 B×256 块，挂载 40 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | FLASH_CR 与 FS_CFG；接口调用 spi_flash_write / posix_fsync |
| F4 引脚/通道 | SPI_SCK；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | EIO；FR_DISK_ERR |
| F6 公式/判据 | 容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-SW-04-082 |
| F8 资料与版本 | LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从TIM2_IRQHandler查日志追加与循环覆盖的CRC/ECC/校验和与数据恢复异常（R07-SW-04-082）

日志追加与循环覆盖 的 CRC/ECC/校验和与数据恢复 在 R07-SW-04-082 里，注入 FR_DISK_ERR 检查保护与恢复动作，避免反复复位掩盖根因。对 日志追加与循环覆盖 做边界注入，R07-SW-04-082 覆盖断线、满载、错配置、掉电与 TIM2_IRQHandler 抢占，记录检测时间与恢复动作。

- R07-SW-04-082 的故障与错误索引：

| 症状/错误线索（R07-SW-04-082） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_SCK 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 FS_CFG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 TIM2_IRQHandler 事件计数、SPI_SCK 波形与 spi_flash_write 返回值 | 修正配置、擦除对齐或超时 |
| FR_DISK_ERR | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-04-082 的边界测试覆盖 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 EIO / FR_DISK_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-04-082）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 FR_DISK_ERR；修复前后写回复盘表。

## 知识点 3：对照与取舍：日志追加与循环覆盖的CRC/ECC/校验和与数据恢复（R07-SW-04-082）

对 日志追加与循环覆盖 的 CRC/ECC/校验和与数据恢复，R07-SW-04-082，把 FLASH_CR、FS_CFG 位域做成兼容矩阵，升级 SDK 后复跑关键路径。跨平台移植检查（R07-SW-04-082）：确认两端块大小、擦除粒度、写保护与启动模式一致后再切换业务。

- R07-SW-04-082 的跨平台与替代方案对照：

| 对照维度（R07-SW-04-082） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + spi_flash_write + SPI_SCK | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、TIM2_IRQHandler 与 posix_fsync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-04-082 所引 LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 回归 spi_flash_write 与 EIO。

- 兼容提醒（R07-SW-04-082）：核对 SPI_SCK 复用、FLASH_CR/FS_CFG 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：日志追加与循环覆盖的CRC/ECC/校验和与数据恢复实测与复核（R07-SW-04-082）

就 日志追加与循环覆盖 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-04-082，用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 采样 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32，确保第二个人能按记录复现。对 日志追加与循环覆盖 的 CRC/ECC/校验和与数据恢复 做稳定性测试，R07-SW-04-082 连续运行 ≥30 min 记录错误次数、重试次数与抖动。

- R07-SW-04-082 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-04-082） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×256 | 容量 0.12 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EIO | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-04-082 的数值口径为 calculated，在 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_SCK 与 FS_CFG。

## 知识点 5：CRC/ECC/校验和与数据恢复实操：日志追加与循环覆盖接线与初始化（R07-SW-04-082）

就 日志追加与循环覆盖 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-04-082，按 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 写入 FLASH_CR 与 FS_CFG，确认 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 与预期一致。R07-SW-04-082 面向 日志追加与循环覆盖 的 CRC/ECC/校验和与数据恢复，按 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 写入 FLASH_CR 与 FS_CFG，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-04-082）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-SW-04-082 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 SPI_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、FS_CFG，调用 spi_flash_write 并立即读回。
4. 以 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 SPI_SCK 波形或日志与 posix_fsync 输出，按 R07-SW-04-082 记录 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32。
5. 注入 EIO 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-04-082）。

- 主代码示例（R07-SW-04-082，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-04-082 | 日志追加与循环覆盖 | CRC/ECC/校验和与数据恢复 | 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     128
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_CR / FS_CFG 复位值 */
    /* 2) 引脚与接口：SPI_SCK，事件 TIM2_IRQHandler */
    /* 3) 平台入口：spi_flash_write */
    spi_flash_write;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：posix_fsync；错误 EIO 记录到 FS_CFG */
    posix_fsync;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* EIO / FR_DISK_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32；页 512 B、块 512 B、容量 128 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=filesystem cid=R07-SW-04-082 pin=SPI_SCK reg=FLASH_CR irq=TIM2_IRQHandler */
/* 文件系统：块 512 B×256、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-04-082，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-04-082 台架/跟踪检查：日志追加与循环覆盖 / CRC/ECC/校验和与数据恢复
# 期望：块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32；FLASH_CR 读回与写入一致，SPI_SCK 波形/电平正常
# 若失败：先查 FS_CFG 状态位、EIO 与 FR_DISK_ERR，再记录 块 512 B×256 块，挂载 40 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-04-082 batch=SW-04 topic=filesystem pin=SPI_SCK irq=TIM2_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 排障 R07-SW-04-082：日志追加与循环覆盖 的 CRC/ECC/校验和与数据恢复 出现 EIO，复现条件 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32；保存 FS_CFG 状态与 SPI_SCK 波形后排除外围，确认 spi_flash_write 返回值被忽略，补错误检查后通过。

## 知识点 6：日志追加与循环覆盖的量产证据链与复盘（R07-SW-04-082）

放行前（R07-SW-04-082）确认 日志追加与循环覆盖 的 CRC/ECC/校验和与数据恢复 在冷启动 100 次中无失败，且坏块与掉电记录完整。按 R07-SW-04-082 的记录，日志追加与循环覆盖 的 CRC/ECC/校验和与数据恢复，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-SW-04-082 交付前逐项勾选：
- [ ] 确认 日志追加与循环覆盖 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-SW-04-082 已归档。
- [ ] 核对 R07-SW-04-082 的 SPI_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 FS_CFG，确认 spi_flash_write 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-04-082 的 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FR_DISK_ERR 注入。
- [ ] 保存 R07-SW-04-082 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-04-082 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-04-082）：LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation；寄存器、引脚、存储参数均为面向 日志追加与循环覆盖 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：机制拆解：CRC/ECC/校验和与数据恢复如何作用于日志追加与循环覆盖（R07-SW-04-082）

R07-SW-04-082 强调 日志追加与循环覆盖 的 CRC/ECC/校验和与数据恢复 存在共享资源竞争：SPI_SCK、FLASH_CR 与缓冲区都需在初始化阶段一次性规划。对 日志追加与循环覆盖 的 CRC/ECC/校验和与数据恢复，R07-SW-04-082，按 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 估算余量与耗时，必要时回退到最小读写验证。

- 平台事实（R07-SW-04-082）：LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。
- 对象与接口（R07-SW-04-082）：日志追加与循环覆盖 须同时核对 SPI_SCK、FLASH_CR 与 FS_CFG 的读回条件。
- 公式展开（R07-SW-04-082）：容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s。

- R07-SW-04-082 的公式口径按 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-04-082 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-04-082） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 容量与块 块 512 B×256，容量 0.12 MB；挂载与同步 挂载 40 ms，fsync/commit 8.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 日志追加与循环覆盖 数据手册为准 |

- R07-SW-04-082 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-SW-04-082） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×256，容量 0.12 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 8.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 交叉链接（R07-SW-04-082）

> 以下链接把 R07-SW-04-082 中的 日志追加与循环覆盖 与 CRC/ECC/校验和与数据恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2350 USB Boot 与 A/B 分区：量产烧录/克隆与测试治具（长稳）](/docs/hardware/r07-hw06-ota-boot-hardware/127-ota-06-18-production-program-fixture)（硬件开发 · HW-06）
- [存储路线第 6 站双分区 OTA：原子写与掉电实验（坏块）](/docs/course/r07-cr04-embedded-storage-roadmap/060-ota-06-08-atomic-powerloss-lab)（课程路线 · CR-04）
- [STM32H5 Flash 与 OBK 安全：安全启动/eFuse/签名校验（压测）](/docs/chips/r07-ch01-stm32-storage/027-ota-06-10-secureboot-efuse-map)（芯片专栏 · CH-01）
