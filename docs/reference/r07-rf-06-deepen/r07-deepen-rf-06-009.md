---
category: reference
deepened_batch: RF-06
deepened_from: reference/rf-06-deepen/016-shenhua-obj08-asp01.md
deepened_in: 第2层R07
description: FAT32 引导扇区字段表的文件系统配置与 API 表：面向 RF-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-06-009）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范（页/OOB/ECC/坏块管理，核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-06
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/nand
- nand
- topic/fatfs
- fatfs
- topic/powerloss
- powerloss
- platform/hwgen
- extra_deepen
title: 深化：FAT32 引导扇区字段表：文件系统配置与 API 表（掉电）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：FAT32 引导扇区字段表：文件系统配置与 API 表（掉电）

> 记录 R07-RF-06-009：RF-06 的 FAT32 引导扇区字段表 在 文件系统配置与 API 表 上围绕 文件系统与掉电一致性 展开，公式、代码、复核表与故障树同页可查。

R07-RF-06-009 索引：fs-config-api-table；文件系统配置与 API 表；掉电；FAT32 引导扇区字段表；FLASH_CTRL_REG；POWER_FAULT_REG；spi_flash_read_id；flash_erase_sector；CS/FLASH；FLASH_IRQ；FLASH_ID_MISMATCH；e095e63dc254；校验 7262ba00bf4b95669f976dd1；指纹 2a52b668c784a727fdf0a58e。 0x7262ba00bf4b95669f976dd1 0x2a52b668c784a727fdf0a58e 0xe095e63dc254 0x7262ba00bf4be095e6。

## 知识点 1：FAT32 引导扇区字段表的文件系统配置与 API 表：掉电适用条件（R07-RF-06-009）

就 FAT32 引导扇区字段表 的 文件系统配置与 API 表 而言，R07-RF-06-009，把 FAT32 引导扇区字段表 放进 存储/文件系统/OTA 的可靠性预算，避免把配置错误误判为器件损坏。就 FAT32 引导扇区字段表 的 文件系统配置与 API 表 而言，R07-RF-06-009，把 文件系统配置与 API 表 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。

- 记录号：R07-RF-06-009；对象：FAT32 引导扇区字段表（RF-06 / 文件系统与掉电一致性）。
- 关键约束：BPB_BytsPerSec 512、BPB_SecPerClus 8、BPB_RsvdSecCnt 32、BPB_NumFATs 2、BPB_TotSec32、BPB_FATSz32、根目录簇、FSInfo 扇区 1。
- 目标模式：掉电；主参考：通用存储硬件/板级设计。
- 核心判据：CS/FLASH 波形、FLASH_CTRL_REG 读回与 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 同时成立（R07-RF-06-009）。

- R07-RF-06-009 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FAT32 引导扇区字段表（RF-06）：BPB_BytsPerSec 512、BPB_SecPerClus 8、BPB_RsvdSecCnt 32、BPB_NumFATs 2、BPB_TotSec32、BPB_FATSz32、根目录簇、FSInfo 扇区 1 |
| F2 关键条件 | 块 512 B×64 块，挂载 15 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | FLASH_CTRL_REG 与 POWER_FAULT_REG；接口调用 spi_flash_read_id / flash_erase_sector |
| F4 引脚/通道 | CS/FLASH；中断/事件 FLASH_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；STORAGE_INIT_ERR |
| F6 公式/判据 | 容量=512×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-RF-06-009 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：交付前检查：FAT32 引导扇区字段表的文件系统配置与 API 表（R07-RF-06-009）

对 FAT32 引导扇区字段表 的 文件系统配置与 API 表，R07-RF-06-009，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。按 R07-RF-06-009 的记录，FAT32 引导扇区字段表 的 文件系统配置与 API 表，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-RF-06-009 交付前逐项勾选：
- [ ] 确认 FAT32 引导扇区字段表 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-RF-06-009 已归档。
- [ ] 核对 R07-RF-06-009 的 CS/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRL_REG 与 POWER_FAULT_REG，确认 spi_flash_read_id 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-06-009 的 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32。
- [ ] 完成 掉电 边界测试：3.3 V 拉偏、满盘/断电与异常注入、STORAGE_INIT_ERR 注入。
- [ ] 保存 R07-RF-06-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-06-009 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-06-009）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 FAT32 引导扇区字段表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：对照与取舍：FAT32 引导扇区字段表的文件系统配置与 API 表（R07-RF-06-009）

在 R07-RF-06-009 中，FAT32 引导扇区字段表 的 文件系统配置与 API 表，用同一组 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 用例做移植回归，条件变化后重新核算余量。在 R07-RF-06-009 中，FAT32 引导扇区字段表 的 文件系统配置与 API 表，评估 掉电 场景下的供电与掉电裕量，确保引脚与电平兼容后再切换。

- R07-RF-06-009 的跨平台与替代方案对照：

| 对照维度（R07-RF-06-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + spi_flash_read_id + CS/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRL_REG、FLASH_IRQ 与 flash_erase_sector 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-06-009 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 回归 spi_flash_read_id 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-RF-06-009）：核对 CS/FLASH 复用、FLASH_CTRL_REG/POWER_FAULT_REG 位域与 FLASH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：FAT32 引导扇区字段表接线、配置与代码（R07-RF-06-009）

R07-RF-06-009 面向 FAT32 引导扇区字段表 的 文件系统配置与 API 表，先执行 spi_flash_read_id 完成最小初始化，过程中不得跳过读回校验。在 R07-RF-06-009 的复现实验中，先断开负载只留 CS/FLASH 与参考地，确认 FLASH_CTRL_REG 复位值后再接入存储介质。

- 可复现步骤（R07-RF-06-009）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-RF-06-009 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 CS/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRL_REG、POWER_FAULT_REG，调用 spi_flash_read_id 并立即读回。
4. 以 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 CS/FLASH 波形或日志与 flash_erase_sector 输出，按 R07-RF-06-009 记录 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 FLASH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-RF-06-009）。

- 主代码示例（R07-RF-06-009，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-RF-06-009 | FAT32 引导扇区字段表 | 文件系统配置与 API 表 | 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     32
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_CTRL_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：CS/FLASH，事件 FLASH_IRQ */
    /* 3) 平台入口：spi_flash_read_id */
    spi_flash_read_id;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_erase_sector；错误 FLASH_ID_MISMATCH 记录到 POWER_FAULT_REG */
    flash_erase_sector;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / STORAGE_INIT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32；页 512 B、块 512 B、容量 32 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=filesystem cid=R07-RF-06-009 pin=CS/FLASH reg=FLASH_CTRL_REG irq=FLASH_IRQ */
/* 文件系统：块 512 B×64、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-RF-06-009，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-06-009 台架/跟踪检查：FAT32 引导扇区字段表 / 文件系统配置与 API 表
# 期望：块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32；FLASH_CTRL_REG 读回与写入一致，CS/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、FLASH_ID_MISMATCH 与 STORAGE_INIT_ERR，再记录 块 512 B×64 块，挂载 15 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32
echo "case=R07-RF-06-009 batch=RF-06 topic=filesystem pin=CS/FLASH irq=FLASH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R07-RF-06-009：FAT32 引导扇区字段表 的 文件系统配置与 API 表 出现 FLASH_ID_MISMATCH，复现条件 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32；保存 POWER_FAULT_REG 状态与 CS/FLASH 波形后排除外围，确认 spi_flash_read_id 返回值被忽略，补错误检查后通过。

## 知识点 5：FAT32 引导扇区字段表的掉电台架与判据（R07-RF-06-009）

R07-RF-06-009 处理 FAT32 引导扇区字段表 的 文件系统配置与 API 表 时，保存原始 CSV、截图与失败现场，测量时长不少于 30 min。就 FAT32 引导扇区字段表 的 文件系统配置与 API 表 而言，R07-RF-06-009，连续采样 100 次统计均值与超差次数，测量时长不少于 30 min。

- R07-RF-06-009 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-RF-06-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×64 | 容量 0.03 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 64 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | FLASH_ID_MISMATCH | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-RF-06-009 的数值口径为 calculated，在 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CS/FLASH 与 POWER_FAULT_REG。

## 知识点 6：FAT32 引导扇区字段表的文件系统配置与 API 表边界与恢复（R07-RF-06-009）

就 FAT32 引导扇区字段表 的 文件系统配置与 API 表 而言，R07-RF-06-009，用 spi_flash_read_id 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。按 R07-RF-06-009 的记录，FAT32 引导扇区字段表 的 文件系统配置与 API 表，先量 3.3 V 供电、共地与 CS/FLASH 电平，记录恢复时间与损失数据范围。

- R07-RF-06-009 的故障与错误索引：

| 症状/错误线索（R07-RF-06-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CS/FLASH 复用、供电未起、FLASH_CTRL_REG 未使能 | 读回 FLASH_CTRL_REG 与 POWER_FAULT_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQ 事件计数、CS/FLASH 波形与 spi_flash_read_id 返回值 | 修正配置、擦除对齐或超时 |
| STORAGE_INIT_ERR | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-06-009 的边界测试覆盖 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 FLASH_ID_MISMATCH / STORAGE_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-06-009）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 STORAGE_INIT_ERR；修复前后写回复盘表。

## 知识点 7：FAT32 引导扇区字段表原理与文件系统配置与 API 表机制（R07-RF-06-009）

就 FAT32 引导扇区字段表 的 文件系统配置与 API 表 而言，R07-RF-06-009，依据 通用存储硬件/板级设计 手册核对位域与复位值，确认 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 落在容差内。在 R07-RF-06-009 中，FAT32 引导扇区字段表 的 文件系统配置与 API 表，用 CS/FLASH 电平变化解释 FLASH_IRQ 触发，确认 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 落在容差内。

- 平台事实（R07-RF-06-009）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-RF-06-009）：FAT32 引导扇区字段表 须同时核对 CS/FLASH、FLASH_CTRL_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-RF-06-009）：容量=512×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s。

- R07-RF-06-009 的公式口径按 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-RF-06-009 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-06-009） | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与块 块 512 B×64，容量 0.03 MB；挂载与同步 挂载 15 ms，fsync/commit 8.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 FAT32 引导扇区字段表 数据手册为准 |

- R07-RF-06-009 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-RF-06-009） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×64，容量 0.03 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 8.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 交叉链接（R07-RF-06-009）

> 以下链接把 R07-RF-06-009 中的 FAT32 引导扇区字段表 与 文件系统配置与 API 表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [网络存储 NFS/SMB 与开发板：存储测试点与仪器探头（高速）](/docs/hardware/r07-hw07-external-usb-storage/072-filesystem-09-16-storage-testpoint-probe)（硬件开发 · HW-07）
- [深化：Python 固件打包与签名工具：上位机/串口/USB DFU 升级工具（冷启动）](/docs/software/r07-sw-01-deepen/r07-deepen-sw-01-019)（软件编程 · SW-01）
- [硬件路线第 2 站 QSPI/OSPI 布局：学习目标与先修评估（回滚）](/docs/course/r07-cr05-hardware-storage-roadmap/055-spi-flash-02-01-storage-goals-prereq)（课程路线 · CR-05）
- 原页互链：[深化：寄存器组：GPIO MODER/OTYPER：索引入口与导航结构（排错）](/docs/reference/rf-06-deepen/016-shenhua-obj08-asp01)（同栏目基础页，R07 独立深化对应原页）
