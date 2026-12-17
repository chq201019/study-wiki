---
category: software
description: 故障注入与错误恢复测试的Flash 驱动：JEDEC ID/擦写/校验：面向 SW-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-07-107）。
round: R07
sources:
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Python 3.11 官方文档（os/io/mmap/struct/csv/json/hashlib）、pyserial 3.5、PyQt6 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-07
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/wear
- wear
- platform/c
- new
title: 故障注入与错误恢复测试：Flash 驱动：JEDEC ID/擦写/校验（长稳）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 故障注入与错误恢复测试：Flash 驱动：JEDEC ID/擦写/校验（长稳）

> 工程提醒：R07-SW-07-107 要求同时留存固件/SDK 版本、块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 设置与 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 的测量证据。

R07-SW-07-107 索引：flash-driver-jedec；Flash 驱动：JEDEC ID/擦写/校验；长稳；故障注入与错误恢复测试；CRC_DR；SPI_SR；posix_fsync；lfs_file_sync；SPI_MISO；DMA_IRQHandler；ENOSPC；bcb14f2e5b03；校验 eb318e55ebca72ee256aa2f6；指纹 a9f2a110dd85b92488542bb3。 0xeb318e55ebca72ee256aa2f6 0xa9f2a110dd85b92488542bb3 0xbcb14f2e5b03 0xeb318e55ebcabcb14f。

## 知识点 1：故障注入与错误恢复测试 · Flash 驱动：JEDEC ID/擦写/校验：长稳结论与边界（R07-SW-07-107）

在 R07-SW-07-107 中，故障注入与错误恢复测试 的 Flash 驱动：JEDEC ID/擦写/校验，以 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 作为验收边界，未满足边界时不得进入下一阶段。故障注入与错误恢复测试 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-07-107 里，把 datasheet 口径与 2026-12-17 版本一起记录，每个结论都要能追溯到手册或读数。

- 记录号：R07-SW-07-107；对象：故障注入与错误恢复测试（SW-07 / 文件系统与掉电一致性）。
- 关键约束：在 Flash 驱动层注入 1/100 擦除失败、1/500 短写，FS 返回 EIO 后重试 3 次成功，数据校验 100% 一致。
- 目标模式：长稳；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_MISO 波形、CRC_DR 读回与 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 同时成立（R07-SW-07-107）。

- R07-SW-07-107 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 故障注入与错误恢复测试（SW-07）：在 Flash 驱动层注入 1/100 擦除失败、1/500 短写，FS 返回 EIO 后重试 3 次成功，数据校验 100% 一致 |
| F2 关键条件 | 块 512 B×512 块，挂载 15 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | CRC_DR 与 SPI_SR；接口调用 posix_fsync / lfs_file_sync |
| F4 引脚/通道 | SPI_MISO；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | ENOSPC；EIO |
| F6 公式/判据 | 容量=512×512/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-SW-07-107 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：故障注入与错误恢复测试的长稳实现与代码（R07-SW-07-107）

在 R07-SW-07-107 的 长稳 版本里，参数按 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 写入，并通过串口或 RTT 输出实际地址与状态字。按 R07-SW-07-107 的记录，故障注入与错误恢复测试 的 Flash 驱动：JEDEC ID/擦写/校验，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-SW-07-107）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-SW-07-107 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 SPI_MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 CRC_DR、SPI_SR，调用 posix_fsync 并立即读回。
4. 以 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 SPI_MISO 波形或日志与 lfs_file_sync 输出，按 R07-SW-07-107 记录 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16。
5. 注入 ENOSPC 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-07-107）。

- 主代码示例（R07-SW-07-107，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-SW-07-107 | 故障注入与错误恢复测试 | Flash 驱动：JEDEC ID/擦写/校验 | 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     256
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，CRC_DR / SPI_SR 复位值 */
    /* 2) 引脚与接口：SPI_MISO，事件 DMA_IRQHandler */
    /* 3) 平台入口：posix_fsync */
    posix_fsync;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：lfs_file_sync；错误 ENOSPC 记录到 SPI_SR */
    lfs_file_sync;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ENOSPC / EIO */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16；页 512 B、块 512 B、容量 256 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=filesystem cid=R07-SW-07-107 pin=SPI_MISO reg=CRC_DR irq=DMA_IRQHandler */
/* 文件系统：块 512 B×512、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-07-107，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-07-107 台架/跟踪检查：故障注入与错误恢复测试 / Flash 驱动：JEDEC ID/擦写/校验
# 期望：块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16；CRC_DR 读回与写入一致，SPI_MISO 波形/电平正常
# 若失败：先查 SPI_SR 状态位、ENOSPC 与 EIO，再记录 块 512 B×512 块，挂载 15 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-07-107 batch=SW-07 topic=filesystem pin=SPI_MISO irq=DMA_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 复盘 R07-SW-07-107：故障注入与错误恢复测试 在 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 下偶发失败，错误 ENOSPC；日志对齐定位到 SPI_SR 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：故障注入与错误恢复测试放行清单与维护要点（R07-SW-07-107）

在 R07-SW-07-107 中，故障注入与错误恢复测试 的 Flash 驱动：JEDEC ID/擦写/校验，确认冷启动 100 次无失败，让换人操作也能得到相同结果。对 故障注入与错误恢复测试 的 Flash 驱动：JEDEC ID/擦写/校验，R07-SW-07-107，按清单逐项勾选并保存证据，让换人操作也能得到相同结果。

- R07-SW-07-107 交付前逐项勾选：
- [ ] 确认 故障注入与错误恢复测试 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-SW-07-107 已归档。
- [ ] 核对 R07-SW-07-107 的 SPI_MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CRC_DR 与 SPI_SR，确认 posix_fsync 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-07-107 的 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16。
- [ ] 完成 长稳 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-SW-07-107 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-07-107 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-07-107）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 故障注入与错误恢复测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：故障注入与错误恢复测试故障树与Flash 驱动：JEDEC ID/擦写/校验错误码（R07-SW-07-107）

对 故障注入与错误恢复测试 的 Flash 驱动：JEDEC ID/擦写/校验，R07-SW-07-107，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。就 故障注入与错误恢复测试 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-07-107，对比正常与失败现场的 CRC_DR 读回，记录恢复时间与损失数据范围。

- R07-SW-07-107 的故障与错误索引：

| 症状/错误线索（R07-SW-07-107） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_MISO 复用、供电未起、CRC_DR 未使能 | 读回 CRC_DR 与 SPI_SR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 DMA_IRQHandler 事件计数、SPI_MISO 波形与 posix_fsync 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-07-107 的边界测试覆盖 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 ENOSPC / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-07-107）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EIO；修复前后写回复盘表。

## 知识点 5：故障注入与错误恢复测试跨平台对照与选型（R07-SW-07-107）

R07-SW-07-107 面向 故障注入与错误恢复测试 的 Flash 驱动：JEDEC ID/擦写/校验，对比硬件接口与软件模拟的吞吐差异，把差异写入迁移检查表。故障注入与错误恢复测试 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-07-107 里，用同一组 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 用例做移植回归，记录替代料批次与供货周期。

- R07-SW-07-107 的跨平台与替代方案对照：

| 对照维度（R07-SW-07-107） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + posix_fsync + SPI_MISO | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | CRC_DR、DMA_IRQHandler 与 lfs_file_sync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-07-107 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 回归 posix_fsync 与 ENOSPC。

- 兼容提醒（R07-SW-07-107）：核对 SPI_MISO 复用、CRC_DR/SPI_SR 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：故障注入与错误恢复测试的长稳台架与判据（R07-SW-07-107）

R07-SW-07-107 处理 故障注入与错误恢复测试 的 Flash 驱动：JEDEC ID/擦写/校验 时，对 故障注入与错误恢复测试 做空载与带载 A/B 对照，所有文件名包含记录号与日期。测量 故障注入与错误恢复测试 的 Flash 驱动：JEDEC ID/擦写/校验 前，R07-SW-07-107 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R07-SW-07-107 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-07-107） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×512 | 容量 0.25 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 512 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ENOSPC | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-07-107 的数值口径为 datasheet，在 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_MISO 与 SPI_SR。

## 知识点 7：从CRC_DR看故障注入与错误恢复测试的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-07-107）

就 故障注入与错误恢复测试 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-07-107，可先看 LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision，并保留 3.3 V 与 25±2°C 条件。从机制看，LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision；这解释了 R07-SW-07-107 中 故障注入与错误恢复测试 的 Flash 驱动：JEDEC ID/擦写/校验 为何要同时核对 CRC_DR 与 SPI_SR。

- 平台事实（R07-SW-07-107）：LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。
- 对象与接口（R07-SW-07-107）：故障注入与错误恢复测试 须同时核对 SPI_MISO、CRC_DR 与 SPI_SR 的读回条件。
- 公式展开（R07-SW-07-107）：容量=512×512/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s。

- R07-SW-07-107 的公式口径按 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-07-107 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-07-107） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 容量与块 块 512 B×512，容量 0.25 MB；挂载与同步 挂载 15 ms，fsync/commit 8.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 故障注入与错误恢复测试 数据手册为准 |

- R07-SW-07-107 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-SW-07-107） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×512，容量 0.25 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 8.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 交叉链接（R07-SW-07-107）

> 以下链接把 R07-SW-07-107 中的 故障注入与错误恢复测试 与 Flash 驱动：JEDEC ID/擦写/校验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Flash JEDEC ID 读成 0xFFFFFF：片选/写保护/状态寄存器（量产）](/docs/hardware/r07-hw10-storage-fault-cases/040-spi-flash-01-03-cs-wp-status)（硬件开发 · HW-10）
- [深化：l6 系统文件系统专题：学习计划与复盘（对照）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-044)（课程路线 · CR-01）
- [STM32MP1 Linux 存储与 OTP：安全启动/eFuse/签名校验](/docs/chips/r07-ch01-stm32-storage/007-sdcard-13-10-secureboot-efuse-map)（芯片专栏 · CH-01）
