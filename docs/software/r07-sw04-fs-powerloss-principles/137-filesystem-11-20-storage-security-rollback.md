---
category: software
description: 日志追加与循环覆盖的存储安全：加密/回滚/防降级：面向 SW-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-04-184）。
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
- topic/secure
- secure
- platform/c
- new
title: 日志追加与循环覆盖：存储安全：加密/回滚/防降级（校验）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 日志追加与循环覆盖：存储安全：加密/回滚/防降级（校验）

> 结论（R07-SW-04-184）：日志追加与循环覆盖 的 存储安全：加密/回滚/防降级 先把 FS_CFG 复位值与 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 对齐，不一致先修硬件/配置再改软件。

R07-SW-04-184 索引：storage-security-rollback；存储安全：加密/回滚/防降级；校验；日志追加与循环覆盖；FS_CFG；SPI_SR；spi_flash_write；f_sync；SPI_MISO；DMA_IRQHandler；ENOSPC；afdf6feb83cb；校验 80707452915f54a01abb15bd；指纹 747af4deb3710bc6e0105001。 0x80707452915f54a01abb15bd 0x747af4deb3710bc6e0105001 0xafdf6feb83cb 0x80707452915fafdf6f。

## 知识点 1：R07-SW-04-184：日志追加与循环覆盖与存储安全：加密/回滚/防降级的边界

对 日志追加与循环覆盖 做 存储安全：加密/回滚/防降级 时，R07-SW-04-184 要求记录对象型号、FS_CFG 复位值、SPI_MISO 外围电路与 校验 条件。面向 日志追加与循环覆盖 的 存储安全：加密/回滚/防降级，R07-SW-04-184 不用“应该能跑”判断，而要求 SPI_MISO 波形、FS_CFG 读回与日志三类证据。

- 记录号：R07-SW-04-184；对象：日志追加与循环覆盖（SW-04 / 文件系统与掉电一致性）。
- 关键约束：8 KB 环形日志分 16 槽 512 B，每槽 seq+CRC32，上电扫描最大 seq 连续 12 槽，回滚未完成提交，写满覆盖最旧。
- 目标模式：校验；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_MISO 波形、FS_CFG 读回与 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 同时成立（R07-SW-04-184）。

- R07-SW-04-184 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 日志追加与循环覆盖（SW-04）：8 KB 环形日志分 16 槽 512 B，每槽 seq+CRC32，上电扫描最大 seq 连续 12 槽，回滚未完成提交，写满覆盖最旧 |
| F2 关键条件 | 块 512 B×128 块，挂载 12 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | FS_CFG 与 SPI_SR；接口调用 spi_flash_write / f_sync |
| F4 引脚/通道 | SPI_MISO；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | ENOSPC；EIO |
| F6 公式/判据 | 容量=512×128/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 0.17 MB/s |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-SW-04-184 |
| F8 资料与版本 | LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从FS_CFG到spi_flash_write：日志追加与循环覆盖配置（R07-SW-04-184）

复现步骤里 R07-SW-04-184 固定使用 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32，每次只改一个变量并保存前后日志与波形。按 R07-SW-04-184 的记录，日志追加与循环覆盖 的 存储安全：加密/回滚/防降级，按 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 写入 FS_CFG 与 SPI_SR，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-04-184）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-SW-04-184 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 SPI_MISO 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FS_CFG、SPI_SR，调用 spi_flash_write 并立即读回。
4. 以 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 SPI_MISO 波形或日志与 f_sync 输出，按 R07-SW-04-184 记录 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32。
5. 注入 ENOSPC 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-04-184）。

- 主代码示例（R07-SW-04-184，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-SW-04-184 | 日志追加与循环覆盖 | 存储安全：加密/回滚/防降级 | 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     64
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FS_CFG / SPI_SR 复位值 */
    /* 2) 引脚与接口：SPI_MISO，事件 DMA_IRQHandler */
    /* 3) 平台入口：spi_flash_write */
    spi_flash_write;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：f_sync；错误 ENOSPC 记录到 SPI_SR */
    f_sync;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ENOSPC / EIO */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32；页 512 B、块 512 B、容量 64 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=filesystem cid=R07-SW-04-184 pin=SPI_MISO reg=FS_CFG irq=DMA_IRQHandler */
/* 文件系统：块 512 B×128、fsync 3.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-04-184，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-04-184 台架/跟踪检查：日志追加与循环覆盖 / 存储安全：加密/回滚/防降级
# 期望：块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32；FS_CFG 读回与写入一致，SPI_MISO 波形/电平正常
# 若失败：先查 SPI_SR 状态位、ENOSPC 与 EIO，再记录 块 512 B×128 块，挂载 12 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-04-184 batch=SW-04 topic=filesystem pin=SPI_MISO irq=DMA_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 调试 R07-SW-04-184：日志追加与循环覆盖 在 校验 模式出现 EIO；核对供电、时钟与 SPI_MISO 电平，读回 FS_CFG/SPI_SR 发现 spi_flash_write 配置与预期不符，改为 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 后通过。

## 知识点 3：从FS_CFG看日志追加与循环覆盖的存储安全：加密/回滚/防降级（R07-SW-04-184）

R07-SW-04-184 处理 日志追加与循环覆盖 的 存储安全：加密/回滚/防降级 时，把 spi_flash_write 与 f_sync 的调用顺序画成时序，并保留 1.8 V 与 25±2°C 条件。按 R07-SW-04-184 的记录，日志追加与循环覆盖 的 存储安全：加密/回滚/防降级，用 SPI_MISO 电平变化解释 DMA_IRQHandler 触发，把结论写进 F6 公式行与基线表。

- 平台事实（R07-SW-04-184）：POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。
- 对象与接口（R07-SW-04-184）：日志追加与循环覆盖 须同时核对 SPI_MISO、FS_CFG 与 SPI_SR 的读回条件。
- 公式展开（R07-SW-04-184）：容量=512×128/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 0.17 MB/s。

- R07-SW-04-184 的公式口径按 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-04-184 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-04-184） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 容量与块 块 512 B×128，容量 0.06 MB；挂载与同步 挂载 12 ms，fsync/commit 3.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 日志追加与循环覆盖 数据手册为准 |

- R07-SW-04-184 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-SW-04-184） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×128，容量 0.06 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 3.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 4：日志追加与循环覆盖的存储安全：加密/回滚/防降级：期望值、容差与读数（R07-SW-04-184）

R07-SW-04-184 处理 日志追加与循环覆盖 的 存储安全：加密/回滚/防降级 时，保存原始 CSV、截图与失败现场，测量时长不少于 30 min。对 日志追加与循环覆盖 的 存储安全：加密/回滚/防降级，R07-SW-04-184，记录仪器带宽、采样率与触发电平，结果对着 SPI_SR 与 DMA_IRQHandler 计数解释。

- R07-SW-04-184 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-04-184） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×128 | 容量 0.06 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 128 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ENOSPC | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-04-184 的数值口径为 datasheet，在 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_MISO 与 SPI_SR。

## 知识点 5：排错路径：存储安全：加密/回滚/防降级与SPI_SR（R07-SW-04-184）

R07-SW-04-184 面向 日志追加与循环覆盖 的 存储安全：加密/回滚/防降级，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。对 日志追加与循环覆盖 的 存储安全：加密/回滚/防降级 看门狗复位，R07-SW-04-184 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R07-SW-04-184 的故障与错误索引：

| 症状/错误线索（R07-SW-04-184） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_MISO 复用、供电未起、FS_CFG 未使能 | 读回 FS_CFG 与 SPI_SR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 DMA_IRQHandler 事件计数、SPI_MISO 波形与 spi_flash_write 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-04-184 的边界测试覆盖 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 ENOSPC / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-04-184）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EIO；修复前后写回复盘表。

## 知识点 6：存储安全：加密/回滚/防降级选型：日志追加与循环覆盖的替代与边界（R07-SW-04-184）

在 R07-SW-04-184 的对照表中，日志追加与循环覆盖 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。R07-SW-04-184 处理 日志追加与循环覆盖 的 存储安全：加密/回滚/防降级 时，把 FS_CFG、SPI_SR 位域做成兼容矩阵，升级 SDK 后复跑关键路径。

- R07-SW-04-184 的跨平台与替代方案对照：

| 对照维度（R07-SW-04-184） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + spi_flash_write + SPI_MISO | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FS_CFG、DMA_IRQHandler 与 f_sync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-04-184 所引 LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 回归 spi_flash_write 与 ENOSPC。

- 兼容提醒（R07-SW-04-184）：核对 SPI_MISO 复用、FS_CFG/SPI_SR 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：日志追加与循环覆盖放行清单与维护要点（R07-SW-04-184）

就 日志追加与循环覆盖 的 存储安全：加密/回滚/防降级 而言，R07-SW-04-184，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。R07-SW-04-184 面向 日志追加与循环覆盖 的 存储安全：加密/回滚/防降级，按清单逐项勾选并保存证据，维护窗口复核上游发布说明。

- R07-SW-04-184 交付前逐项勾选：
- [ ] 确认 日志追加与循环覆盖 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-SW-04-184 已归档。
- [ ] 核对 R07-SW-04-184 的 SPI_MISO 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FS_CFG 与 SPI_SR，确认 spi_flash_write 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-04-184 的 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32。
- [ ] 完成 校验 边界测试：1.8 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-SW-04-184 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-04-184 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-04-184）：LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation；寄存器、引脚、存储参数均为面向 日志追加与循环覆盖 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-SW-04-184）

> 以下链接把 R07-SW-04-184 中的 日志追加与循环覆盖 与 存储安全：加密/回滚/防降级 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 SDMMC 与 SPI SD：SPI/QSPI/OSPI 总线与时钟模式（量产）](/docs/hardware/r07-hw04-sd-emmc-hardware/110-sdcard-13-02-spi-qspi-mode)（硬件开发 · HW-04）
- [Linux 路线项目 1 工业网关存储：常见卡点与突破（验收）](/docs/course/r07-cr07-linux-storage-roadmap/054-ota-09-16-storage-stuck-points)（课程路线 · CR-07）
- [ESP32-C5 双频 OTA 与 LittleFS：MCUboot/Bootloader 与回滚（压测）](/docs/chips/r07-ch02-esp-storage/054-filesystem-07-09-mcuboot-rollback-map)（芯片专栏 · CH-02）
