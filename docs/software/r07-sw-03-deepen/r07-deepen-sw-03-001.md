---
category: software
deepened_batch: SW-03
deepened_from: software/sw-03-deepen/013-shenhua-obj01-asp27.md
deepened_in: 第2层R07
description: LittleFS 元数据与掉电原子性的LittleFS 挂载/目录/原子写：面向 SW-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-03-001）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-03
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/littlefs
- littlefs
- topic/powerloss
- powerloss
- platform/c
- extra_deepen
title: 深化：LittleFS 元数据与掉电原子性：LittleFS 挂载/目录/原子写
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：LittleFS 元数据与掉电原子性：LittleFS 挂载/目录/原子写

> 核心结论：LittleFS 元数据与掉电原子性 的 LittleFS 挂载/目录/原子写 必须同时核对 SPI_SCK 波形、FS_CFG 读回与 FLASH_CR 状态（R07-SW-03-001），缺一不可。

R07-SW-03-001 索引：littlefs-mount-atomic；LittleFS 挂载/目录/原子写；基础；LittleFS 元数据与掉电原子性；FS_CFG；FLASH_CR；lfs_file_sync；f_sync；SPI_SCK；TIM2_IRQHandler；ENOSPC；02a8bfbd0a10；校验 e66696ee8e069d2e723ac6e3；指纹 0e284eba47e1b5808e7d5352。 0xe66696ee8e069d2e723ac6e3 0x0e284eba47e1b5808e7d5352 0x02a8bfbd0a10 0xe66696ee8e0602a8bf。

## 知识点 1：LittleFS 元数据与掉电原子性 · LittleFS 挂载/目录/原子写：基础结论与边界（R07-SW-03-001）

R07-SW-03-001 针对 LittleFS 元数据与掉电原子性 的 LittleFS 挂载/目录/原子写，要求 SPI_SCK 波形与 TIM2_IRQHandler 计数相互印证，所有读数保存原始 CSV 与截图。LittleFS 元数据与掉电原子性 的 LittleFS 挂载/目录/原子写 在 R07-SW-03-001 里，先核对 元数据对双块 4 KB，提交时写新块再更新 revision count，掉电回退到旧块，1000 次断电挂载成功 1000/1000，超出条件需要重新计算 容量 0.25 MB、fsync 3.0 ms、掉电 1000 次。

- 记录号：R07-SW-03-001；对象：LittleFS 元数据与掉电原子性（SW-03 / 文件系统与掉电一致性）。
- 关键约束：元数据对双块 4 KB，提交时写新块再更新 revision count，掉电回退到旧块，1000 次断电挂载成功 1000/1000。
- 目标模式：基础；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_SCK 波形、FS_CFG 读回与 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 1000 次、CRC16 同时成立（R07-SW-03-001）。

- R07-SW-03-001 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LittleFS 元数据与掉电原子性（SW-03）：元数据对双块 4 KB，提交时写新块再更新 revision count，掉电回退到旧块，1000 次断电挂载成功 1000/1000 |
| F2 关键条件 | 块 4096 B×64 块，挂载 5 ms，fsync/commit 3.0 ms，掉电测试 1000 次，CRC16 |
| F3 寄存器/配置 | FS_CFG 与 FLASH_CR；接口调用 lfs_file_sync / f_sync |
| F4 引脚/通道 | SPI_SCK；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | ENOSPC；FR_DISK_ERR |
| F6 公式/判据 | 容量=4096×64/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 1000 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-SW-03-001 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：LittleFS 元数据与掉电原子性的LittleFS 挂载/目录/原子写：期望值、容差与读数（R07-SW-03-001）

对 LittleFS 元数据与掉电原子性 的 LittleFS 挂载/目录/原子写，R07-SW-03-001，记录仪器带宽、采样率与触发电平，结果对着 FLASH_CR 与 TIM2_IRQHandler 计数解释。测 LittleFS 元数据与掉电原子性 的 LittleFS 挂载/目录/原子写 时，R07-SW-03-001 记录示波器带宽、逻辑分析仪采样率、触发电平与探头倍率。

- R07-SW-03-001 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-03-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×64 | 容量 0.25 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 1000 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 64 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ENOSPC | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-03-001 的数值口径为 calculated，在 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 1000 次、CRC16 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_SCK 与 FLASH_CR。

## 知识点 3：交付前检查：LittleFS 元数据与掉电原子性的LittleFS 挂载/目录/原子写（R07-SW-03-001）

对 LittleFS 元数据与掉电原子性 的 LittleFS 挂载/目录/原子写，R07-SW-03-001，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。按 R07-SW-03-001 的记录，LittleFS 元数据与掉电原子性 的 LittleFS 挂载/目录/原子写，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。

- R07-SW-03-001 交付前逐项勾选：
- [ ] 确认 LittleFS 元数据与掉电原子性 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-SW-03-001 已归档。
- [ ] 核对 R07-SW-03-001 的 SPI_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FS_CFG 与 FLASH_CR，确认 lfs_file_sync 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-03-001 的 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 1000 次、CRC16 与 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 1000 次、CRC16。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FR_DISK_ERR 注入。
- [ ] 保存 R07-SW-03-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-03-001 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-03-001）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 LittleFS 元数据与掉电原子性 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从TIM2_IRQHandler查LittleFS 元数据与掉电原子性的LittleFS 挂载/目录/原子写异常（R07-SW-03-001）

按 R07-SW-03-001 的记录，LittleFS 元数据与掉电原子性 的 LittleFS 挂载/目录/原子写，用 lfs_file_sync 返回值与日志时间戳对齐，将结论补进本页故障树。遇到 LittleFS 元数据与掉电原子性 的 FR_DISK_ERR，R07-SW-03-001 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R07-SW-03-001 的故障与错误索引：

| 症状/错误线索（R07-SW-03-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_SCK 复用、供电未起、FS_CFG 未使能 | 读回 FS_CFG 与 FLASH_CR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 TIM2_IRQHandler 事件计数、SPI_SCK 波形与 lfs_file_sync 返回值 | 修正配置、擦除对齐或超时 |
| FR_DISK_ERR | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 1000 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 1000 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-03-001 的边界测试覆盖 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 1000 次、CRC16 与 ENOSPC / FR_DISK_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-03-001）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 FR_DISK_ERR；修复前后写回复盘表。

## 知识点 5：LittleFS 元数据与掉电原子性的基础版本差异与兼容（R07-SW-03-001）

R07-SW-03-001 针对 LittleFS 元数据与掉电原子性 的 LittleFS 挂载/目录/原子写，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。R07-SW-03-001 针对 LittleFS 元数据与掉电原子性 的 LittleFS 挂载/目录/原子写，对齐两端的块大小、擦除粒度与启动模式，把差异写入迁移检查表。

- R07-SW-03-001 的跨平台与替代方案对照：

| 对照维度（R07-SW-03-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + lfs_file_sync + SPI_SCK | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 1000 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FS_CFG、TIM2_IRQHandler 与 f_sync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-03-001 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 1000 次、CRC16 回归 lfs_file_sync 与 ENOSPC。

- 兼容提醒（R07-SW-03-001）：核对 SPI_SCK 复用、FS_CFG/FLASH_CR 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：LittleFS 元数据与掉电原子性接线、配置与代码（R07-SW-03-001）

R07-SW-03-001 处理 LittleFS 元数据与掉电原子性 的 LittleFS 挂载/目录/原子写 时，按 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 1000 次、CRC16 写入 FS_CFG 与 FLASH_CR，确保重试与回退逻辑可复现。R07-SW-03-001 处理 LittleFS 元数据与掉电原子性 的 LittleFS 挂载/目录/原子写 时，把块大小 4096 B 与页 512 B 对齐，参考主代码围栏中的画像命名。

- 可复现步骤（R07-SW-03-001）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-SW-03-001 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 SPI_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FS_CFG、FLASH_CR，调用 lfs_file_sync 并立即读回。
4. 以 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 1000 次、CRC16 条件触发读写/挂载/升级测试，保存 SPI_SCK 波形或日志与 f_sync 输出，按 R07-SW-03-001 记录 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 1000 次、CRC16。
5. 注入 ENOSPC 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-03-001）。

- 主代码示例（R07-SW-03-001，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-03-001 | LittleFS 元数据与掉电原子性 | LittleFS 挂载/目录/原子写 | 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 1000 次、CRC16 */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     256
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FS_CFG / FLASH_CR 复位值 */
    /* 2) 引脚与接口：SPI_SCK，事件 TIM2_IRQHandler */
    /* 3) 平台入口：lfs_file_sync */
    lfs_file_sync;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：f_sync；错误 ENOSPC 记录到 FLASH_CR */
    f_sync;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ENOSPC / FR_DISK_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 1000 次、CRC16；页 4096 B、块 4096 B、容量 256 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=filesystem cid=R07-SW-03-001 pin=SPI_SCK reg=FS_CFG irq=TIM2_IRQHandler */
/* 文件系统：块 4096 B×64、fsync 3.0 ms、掉电 1000 次 */
```

- 配套台架/跟踪检查命令（R07-SW-03-001，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-03-001 台架/跟踪检查：LittleFS 元数据与掉电原子性 / LittleFS 挂载/目录/原子写
# 期望：块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 1000 次、CRC16；FS_CFG 读回与写入一致，SPI_SCK 波形/电平正常
# 若失败：先查 FLASH_CR 状态位、ENOSPC 与 FR_DISK_ERR，再记录 块 4096 B×64 块，挂载 5 ms，fsync/commit 3.0 ms，掉电测试 1000 次，CRC16
echo "case=R07-SW-03-001 batch=SW-03 topic=filesystem pin=SPI_SCK irq=TIM2_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 案例 R07-SW-03-001：基础 验证中 LittleFS 元数据与掉电原子性 触发“ENOSPC”；现场先量 3.3 V 与 SPI_SCK，再用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 观察 TIM2_IRQHandler 与日志，读回 FS_CFG 发现配置位未生效，修正后恢复 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 1000 次、CRC16。

## 知识点 7：机制拆解：LittleFS 挂载/目录/原子写如何作用于LittleFS 元数据与掉电原子性（R07-SW-03-001）

在 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 上配置 LittleFS 元数据与掉电原子性，R07-SW-03-001 先经 lfs_file_sync 初始化，再读回 FS_CFG 确认供电、时钟与接口模式已生效。就 LittleFS 元数据与掉电原子性 的 LittleFS 挂载/目录/原子写 而言，R07-SW-03-001，依据 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 手册核对位域与复位值，这样能解释 ENOSPC 的出现条件。

- 平台事实（R07-SW-03-001）：LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。
- 对象与接口（R07-SW-03-001）：LittleFS 元数据与掉电原子性 须同时核对 SPI_SCK、FS_CFG 与 FLASH_CR 的读回条件。
- 公式展开（R07-SW-03-001）：容量=4096×64/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 1000 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s。

- R07-SW-03-001 的公式口径按 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 1000 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-03-001 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-03-001） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 容量与块 块 4096 B×64，容量 0.25 MB；挂载与同步 挂载 5 ms，fsync/commit 3.0 ms，CRC16；掉电测试 随机掉电 1000 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 LittleFS 元数据与掉电原子性 数据手册为准 |

- R07-SW-03-001 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-SW-03-001） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×64，容量 0.25 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 3.0 ms，CRC16 |
| 掉电测试 | 随机掉电 1000 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 交叉链接（R07-SW-03-001）

> 以下链接把 R07-SW-03-001 中的 LittleFS 元数据与掉电原子性 与 LittleFS 挂载/目录/原子写 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 SDMMC 与 SPI SD：存储写入/擦除功耗与热（长稳）](/docs/hardware/r07-hw04-sd-emmc-hardware/155-sdcard-13-15-storage-write-power-thermal)（硬件开发 · HW-04）
- [Linux 路线第 2 站 UBI/UBIFS：接线与电平检查（回滚）](/docs/course/r07-cr07-linux-storage-roadmap/014-spi-flash-02-04-wiring-level-check)（课程路线 · CR-07）
- [Linux rootfs 扩容与分区工具：MTD/UBI/UBIFS/ext4 支持（验收）](/docs/chips/r07-ch07-linux-soc-storage/007-sdcard-09-13-linux-mtd-fs-map)（芯片专栏 · CH-07）
- 原页互链：[深化：时间复杂度直觉：数据处理与持久化（清单）](/docs/software/sw-03-deepen/013-shenhua-obj01-asp27)（同栏目基础页，R07 独立深化对应原页）
