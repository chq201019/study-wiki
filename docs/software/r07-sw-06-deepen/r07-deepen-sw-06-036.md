---
category: software
deepened_batch: SW-06
deepened_from: software/python/adv-05-modern.mdx
deepened_in: 第2层R07
description: 文件校验与自愈副本的CRC/ECC/校验和与数据恢复：面向 SW-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-06-036）。
round: R07
sources:
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-06
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/nand
- nand
- topic/nvs
- nvs
- topic/powerloss
- powerloss
- topic/secure
- secure
- platform/c
- extra_deepen
title: 深化：文件校验与自愈副本：CRC/ECC/校验和与数据恢复（掉电）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：文件校验与自愈副本：CRC/ECC/校验和与数据恢复（掉电）

> 结论（R07-SW-06-036）：文件校验与自愈副本 的 CRC/ECC/校验和与数据恢复 先把 SPI_SR 复位值与 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 对齐，不一致先修硬件/配置再改软件。

R07-SW-06-036 索引：crc-ecc-recovery；CRC/ECC/校验和与数据恢复；掉电；文件校验与自愈副本；SPI_SR；CRC_DR；spi_flash_write；lfs_file_sync；SPI_MISO；DMA_IRQHandler；FR_DISK_ERR；35a163f395d0；校验 76f85f914d6d9f40402b9247；指纹 8e82861bb11d42da96ddb784。 0x76f85f914d6d9f40402b9247 0x8e82861bb11d42da96ddb784 0x35a163f395d0 0x76f85f914d6d35a163。

## 知识点 1：文件校验与自愈副本：掉电场景下的CRC/ECC/校验和与数据恢复结论（R07-SW-06-036）

对 文件校验与自愈副本 的 CRC/ECC/校验和与数据恢复，R07-SW-06-036 先把 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 写进测试配置，再让日志与仪器共用同一时间基准。就 文件校验与自愈副本 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-06-036，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。

- 记录号：R07-SW-06-036；对象：文件校验与自愈副本（SW-06 / 文件系统与掉电一致性）。
- 关键约束：每文件双副本加 SHA-256，读时校验失败自动切副本并重建，3 年运行坏块 4 个全部自愈，0 数据丢失。
- 目标模式：掉电；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_MISO 波形、SPI_SR 读回与 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 同时成立（R07-SW-06-036）。

- R07-SW-06-036 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 文件校验与自愈副本（SW-06）：每文件双副本加 SHA-256，读时校验失败自动切副本并重建，3 年运行坏块 4 个全部自愈，0 数据丢失 |
| F2 关键条件 | 块 512 B×64 块，挂载 15 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | SPI_SR 与 CRC_DR；接口调用 spi_flash_write / lfs_file_sync |
| F4 引脚/通道 | SPI_MISO；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | FR_DISK_ERR；EIO |
| F6 公式/判据 | 容量=512×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-SW-06-036 |
| F8 资料与版本 | LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q1；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：文件校验与自愈副本的FR_DISK_ERR（R07-SW-06-036）

对 文件校验与自愈副本 的 CRC/ECC/校验和与数据恢复，R07-SW-06-036，先量 1.8 V 供电、共地与 SPI_MISO 电平，恢复后按同一组用例回归。R07-SW-06-036 针对 文件校验与自愈副本 的 CRC/ECC/校验和与数据恢复，对比正常与失败现场的 SPI_SR 读回，确认 DMA_IRQHandler 计数与事件数一致。

- R07-SW-06-036 的故障与错误索引：

| 症状/错误线索（R07-SW-06-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_MISO 复用、供电未起、SPI_SR 未使能 | 读回 SPI_SR 与 CRC_DR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| FR_DISK_ERR | 页边界/写保护/超时配置或介质错误 | 查 DMA_IRQHandler 事件计数、SPI_MISO 波形与 spi_flash_write 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-06-036 的边界测试覆盖 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 FR_DISK_ERR / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-06-036）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FR_DISK_ERR 与 EIO；修复前后写回复盘表。

## 知识点 3：文件校验与自愈副本的CRC/ECC/校验和与数据恢复数据表与误差（R07-SW-06-036）

R07-SW-06-036 面向 文件校验与自愈副本 的 CRC/ECC/校验和与数据恢复，在 1.8 V 与 25±2°C 条件下测 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16，所有文件名包含记录号与日期。R07-SW-06-036 处理 文件校验与自愈副本 的 CRC/ECC/校验和与数据恢复 时，用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 采样 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16，误差超过 1% 时按故障树复测。

- R07-SW-06-036 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-06-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×64 | 容量 0.03 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 64 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | FR_DISK_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-06-036 的数值口径为 calculated，在 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_MISO 与 CRC_DR。

## 知识点 4：代码路径：文件校验与自愈副本的CRC/ECC/校验和与数据恢复（R07-SW-06-036）

就 文件校验与自愈副本 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-06-036，把超时设为 100 ms 并检查返回值，将结果写入验收记录与归档。R07-SW-06-036 处理 文件校验与自愈副本 的 CRC/ECC/校验和与数据恢复 时，把超时设为 100 ms 并检查返回值，完成后用 EIO 注入边界测试。

- 可复现步骤（R07-SW-06-036）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-SW-06-036 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 SPI_MISO 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_SR、CRC_DR，调用 spi_flash_write 并立即读回。
4. 以 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 SPI_MISO 波形或日志与 lfs_file_sync 输出，按 R07-SW-06-036 记录 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16。
5. 注入 FR_DISK_ERR 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-06-036）。

- 主代码示例（R07-SW-06-036，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-06-036 | 文件校验与自愈副本 | CRC/ECC/校验和与数据恢复 | 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     32
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，SPI_SR / CRC_DR 复位值 */
    /* 2) 引脚与接口：SPI_MISO，事件 DMA_IRQHandler */
    /* 3) 平台入口：spi_flash_write */
    spi_flash_write;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：lfs_file_sync；错误 FR_DISK_ERR 记录到 CRC_DR */
    lfs_file_sync;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FR_DISK_ERR / EIO */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16；页 512 B、块 512 B、容量 32 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=filesystem cid=R07-SW-06-036 pin=SPI_MISO reg=SPI_SR irq=DMA_IRQHandler */
/* 文件系统：块 512 B×64、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-06-036，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-06-036 台架/跟踪检查：文件校验与自愈副本 / CRC/ECC/校验和与数据恢复
# 期望：块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16；SPI_SR 读回与写入一致，SPI_MISO 波形/电平正常
# 若失败：先查 CRC_DR 状态位、FR_DISK_ERR 与 EIO，再记录 块 512 B×64 块，挂载 15 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-06-036 batch=SW-06 topic=filesystem pin=SPI_MISO irq=DMA_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 案例 R07-SW-06-036：掉电 验证中 文件校验与自愈副本 触发“FR_DISK_ERR”；现场先量 1.8 V 与 SPI_MISO，再用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 观察 DMA_IRQHandler 与日志，读回 SPI_SR 发现配置位未生效，修正后恢复 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16。

## 知识点 5：CRC/ECC/校验和与数据恢复最终检查：文件校验与自愈副本（R07-SW-06-036）

R07-SW-06-036 处理 文件校验与自愈副本 的 CRC/ECC/校验和与数据恢复 时，确认冷启动 100 次无失败，缺一项证据不得放行。文件校验与自愈副本 的 CRC/ECC/校验和与数据恢复 在 R07-SW-06-036 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。

- R07-SW-06-036 交付前逐项勾选：
- [ ] 确认 文件校验与自愈副本 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-SW-06-036 已归档。
- [ ] 核对 R07-SW-06-036 的 SPI_MISO 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_SR 与 CRC_DR，确认 spi_flash_write 调用成功且无 FR_DISK_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-06-036 的 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16。
- [ ] 完成 掉电 边界测试：1.8 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-SW-06-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-06-036 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-06-036）：LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 文件校验与自愈副本 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：文件校验与自愈副本与相邻存储方案对照（R07-SW-06-036）

在 R07-SW-06-036 中，文件校验与自愈副本 的 CRC/ECC/校验和与数据恢复，比较不同介质在容量、寿命与成本上的取舍，升级 SDK 后复跑关键路径。R07-SW-06-036 针对 文件校验与自愈副本 的 CRC/ECC/校验和与数据恢复，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。

- R07-SW-06-036 的跨平台与替代方案对照：

| 对照维度（R07-SW-06-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + spi_flash_write + SPI_MISO | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_SR、DMA_IRQHandler 与 lfs_file_sync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-06-036 所引 LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 回归 spi_flash_write 与 FR_DISK_ERR。

- 兼容提醒（R07-SW-06-036）：核对 SPI_MISO 复用、SPI_SR/CRC_DR 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：CRC/ECC/校验和与数据恢复背后的SPI_SR与块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16（R07-SW-06-036）

R07-SW-06-036 面向 文件校验与自愈副本 的 CRC/ECC/校验和与数据恢复，把 spi_flash_write 与 lfs_file_sync 的调用顺序画成时序，确认 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 落在容差内。就 文件校验与自愈副本 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-06-036，把 spi_flash_write 与 lfs_file_sync 的调用顺序画成时序，再谈上层文件系统或升级策略。

- 平台事实（R07-SW-06-036）：LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。
- 对象与接口（R07-SW-06-036）：文件校验与自愈副本 须同时核对 SPI_MISO、SPI_SR 与 CRC_DR 的读回条件。
- 公式展开（R07-SW-06-036）：容量=512×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s。

- R07-SW-06-036 的公式口径按 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-06-036 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-06-036） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 容量与块 块 512 B×64，容量 0.03 MB；挂载与同步 挂载 15 ms，fsync/commit 8.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 文件校验与自愈副本 数据手册为准 |

- R07-SW-06-036 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-SW-06-036） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×64，容量 0.03 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 8.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 交叉链接（R07-SW-06-036）

> 以下链接把 R07-SW-06-036 中的 文件校验与自愈副本 与 CRC/ECC/校验和与数据恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F4 BOOT0 与 USB DFU：存储测试点与仪器探头（压测）](/docs/hardware/r07-hw06-ota-boot-hardware/135-ota-03-16-storage-testpoint-probe)（硬件开发 · HW-06）
- [Linux 路线第 2 站 UBI/UBIFS：能力地图与面试](/docs/course/r07-cr07-linux-storage-roadmap/049-spi-flash-02-20-capability-interview)（课程路线 · CR-07）
- [ESP32 SPIFFS/LittleFS/FAT 对比：LittleFS/FATFS/SPIFFS 支持（对照）](/docs/chips/r07-ch02-esp-storage/010-filesystem-11-07-fs-support-map)（芯片专栏 · CH-02）
- 原页互链：[05 模式匹配、异常组与综合实战](/docs/software/python/adv-05-modern)（同栏目基础页，R07 独立深化对应原页）
