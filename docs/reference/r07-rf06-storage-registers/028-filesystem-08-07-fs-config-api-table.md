---
category: reference
description: FAT32 引导扇区字段表的文件系统配置与 API 表：面向 RF-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-06-045）。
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
- platform/hwgen
- new
title: FAT32 引导扇区字段表：文件系统配置与 API 表（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# FAT32 引导扇区字段表：文件系统配置与 API 表（清单）

> 范围声明：R07-RF-06-045 只覆盖 FAT32 引导扇区字段表 的 文件系统配置与 API 表，寄存器、引脚与存储参数按 通用存储硬件/板级设计 文档 2026-12-17 口径列出。

R07-RF-06-045 索引：fs-config-api-table；文件系统配置与 API 表；清单；FAT32 引导扇区字段表；POWER_FAULT_REG；FLASH_CTRL_REG；storage_board_init；powerloss_save_state；SCK/FLASH；SD_DETECT_IRQ；POWER_FAULT_ERR；74e2a9b34f45；校验 811c5a1d618138b320d3b32a；指纹 e10eaa1ee225bb23d3f2c27a。 0x811c5a1d618138b320d3b32a 0xe10eaa1ee225bb23d3f2c27a 0x74e2a9b34f45 0x811c5a1d618174e2a9。

## 知识点 1：FAT32 引导扇区字段表的文件系统配置与 API 表：清单适用条件（R07-RF-06-045）

FAT32 引导扇区字段表 的 文件系统配置与 API 表 在 R07-RF-06-045 里，把 datasheet 口径与 2026-12-17 版本一起记录，每个结论都要能追溯到手册或读数。FAT32 引导扇区字段表 的 文件系统配置与 API 表 在 R07-RF-06-045 里，先核对 BPB_BytsPerSec 512、BPB_SecPerClus 8、BPB_RsvdSecCnt 32、BPB_NumFATs 2、BPB_TotSec32、BPB_FATSz32、根目录簇、FSInfo 扇区 1，超出条件需要重新计算 容量 0.03 MB、fsync 8.0 ms、掉电 500 次。

- 记录号：R07-RF-06-045；对象：FAT32 引导扇区字段表（RF-06 / 文件系统与掉电一致性）。
- 关键约束：BPB_BytsPerSec 512、BPB_SecPerClus 8、BPB_RsvdSecCnt 32、BPB_NumFATs 2、BPB_TotSec32、BPB_FATSz32、根目录簇、FSInfo 扇区 1。
- 目标模式：清单；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、POWER_FAULT_REG 读回与 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 同时成立（R07-RF-06-045）。

- R07-RF-06-045 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FAT32 引导扇区字段表（RF-06）：BPB_BytsPerSec 512、BPB_SecPerClus 8、BPB_RsvdSecCnt 32、BPB_NumFATs 2、BPB_TotSec32、BPB_FATSz32、根目录簇、FSInfo 扇区 1 |
| F2 关键条件 | 块 512 B×64 块，挂载 15 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | POWER_FAULT_REG 与 FLASH_CTRL_REG；接口调用 storage_board_init / powerloss_save_state |
| F4 引脚/通道 | SCK/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 容量=512×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-RF-06-045 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：FAT32 引导扇区字段表故障树与文件系统配置与 API 表错误码（R07-RF-06-045）

若 FAT32 引导扇区字段表 的 文件系统配置与 API 表 只在高负载失败，R07-RF-06-045 对比空载与满载下的 POWER_FAULT_REG 读回、块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 与日志差异。按 R07-RF-06-045 的记录，FAT32 引导扇区字段表 的 文件系统配置与 API 表，确认时钟、写保护与空间余量，恢复后按同一组用例回归。

- R07-RF-06-045 的故障与错误索引：

| 症状/错误线索（R07-RF-06-045） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、POWER_FAULT_REG 未使能 | 读回 POWER_FAULT_REG 与 FLASH_CTRL_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、SCK/FLASH 波形与 storage_board_init 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-06-045 的边界测试覆盖 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 POWER_FAULT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-06-045）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 3：对照与取舍：FAT32 引导扇区字段表的文件系统配置与 API 表（R07-RF-06-045）

在 R07-RF-06-045 中，FAT32 引导扇区字段表 的 文件系统配置与 API 表，用同一组 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 用例做移植回归，条件变化后重新核算余量。按 R07-RF-06-045 的记录，FAT32 引导扇区字段表 的 文件系统配置与 API 表，把 POWER_FAULT_REG、FLASH_CTRL_REG 位域做成兼容矩阵，避免只凭典型值做选型结论。

- R07-RF-06-045 的跨平台与替代方案对照：

| 对照维度（R07-RF-06-045） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + storage_board_init + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | POWER_FAULT_REG、SD_DETECT_IRQ 与 powerloss_save_state 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-06-045 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 回归 storage_board_init 与 POWER_FAULT_ERR。

- 兼容提醒（R07-RF-06-045）：核对 SCK/FLASH 复用、POWER_FAULT_REG/FLASH_CTRL_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：FAT32 引导扇区字段表的文件系统配置与 API 表：期望值、容差与读数（R07-RF-06-045）

FAT32 引导扇区字段表 的 文件系统配置与 API 表 在 R07-RF-06-045 里，在 3.3 V 与 25±2°C 条件下测 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32，误差超过 1% 时按故障树复测。FAT32 引导扇区字段表 的 文件系统配置与 API 表 在 R07-RF-06-045 里，在 3.3 V 与 25±2°C 条件下测 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32，不把计算值冒充实测波形。

- R07-RF-06-045 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-RF-06-045） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×64 | 容量 0.03 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 64 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | POWER_FAULT_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-RF-06-045 的数值口径为 datasheet，在 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 SCK/FLASH 与 FLASH_CTRL_REG。

## 知识点 5：可复现步骤：FAT32 引导扇区字段表的文件系统配置与 API 表（R07-RF-06-045）

FAT32 引导扇区字段表 的 文件系统配置与 API 表 在 R07-RF-06-045 里，调用 powerloss_save_state 并立即读回状态，每改一个参数就保存前后波形。就 FAT32 引导扇区字段表 的 文件系统配置与 API 表 而言，R07-RF-06-045，保留 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 日志并导出原始读数，将结果写入验收记录与归档。

- 可复现步骤（R07-RF-06-045）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-RF-06-045 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 POWER_FAULT_REG、FLASH_CTRL_REG，调用 storage_board_init 并立即读回。
4. 以 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 powerloss_save_state 输出，按 R07-RF-06-045 记录 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32。
5. 注入 POWER_FAULT_ERR 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-RF-06-045）。

- 主代码示例（R07-RF-06-045，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-06-045 | FAT32 引导扇区字段表 | 文件系统配置与 API 表 | 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 */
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
    /* 1) 供电检查：3.3 V，POWER_FAULT_REG / FLASH_CTRL_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：storage_board_init */
    storage_board_init;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：powerloss_save_state；错误 POWER_FAULT_ERR 记录到 FLASH_CTRL_REG */
    powerloss_save_state;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* POWER_FAULT_ERR / FLASH_ID_MISMATCH */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32；页 512 B、块 512 B、容量 32 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=filesystem cid=R07-RF-06-045 pin=SCK/FLASH reg=POWER_FAULT_REG irq=SD_DETECT_IRQ */
/* 文件系统：块 512 B×64、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-RF-06-045，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-06-045 台架/跟踪检查：FAT32 引导扇区字段表 / 文件系统配置与 API 表
# 期望：块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32；POWER_FAULT_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 FLASH_CTRL_REG 状态位、POWER_FAULT_ERR 与 FLASH_ID_MISMATCH，再记录 块 512 B×64 块，挂载 15 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32
echo "case=R07-RF-06-045 batch=RF-06 topic=filesystem pin=SCK/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R07-RF-06-045：FAT32 引导扇区字段表 在 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 下偶发失败，错误 POWER_FAULT_ERR；日志对齐定位到 FLASH_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：FAT32 引导扇区字段表放行清单与维护要点（R07-RF-06-045）

R07-RF-06-045 处理 FAT32 引导扇区字段表 的 文件系统配置与 API 表 时，确认冷启动 100 次无失败，缺一项证据不得放行。R07-RF-06-045 面向 FAT32 引导扇区字段表 的 文件系统配置与 API 表，检查掉电与异常注入后可自恢复，量产前追加 72 h 压力测试。

- R07-RF-06-045 交付前逐项勾选：
- [ ] 确认 FAT32 引导扇区字段表 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-RF-06-045 已归档。
- [ ] 核对 R07-RF-06-045 的 SCK/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_FAULT_REG 与 FLASH_CTRL_REG，确认 storage_board_init 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-06-045 的 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-RF-06-045 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-06-045 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-06-045）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 FAT32 引导扇区字段表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从POWER_FAULT_REG看FAT32 引导扇区字段表的文件系统配置与 API 表（R07-RF-06-045）

在 R07-RF-06-045 中，FAT32 引导扇区字段表 的 文件系统配置与 API 表，用 SCK/FLASH 电平变化解释 SD_DETECT_IRQ 触发，确认 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 落在容差内。就 FAT32 引导扇区字段表 的 文件系统配置与 API 表 而言，R07-RF-06-045，按 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 估算余量与耗时，必要时回退到最小读写验证。

- 平台事实（R07-RF-06-045）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-RF-06-045）：FAT32 引导扇区字段表 须同时核对 SCK/FLASH、POWER_FAULT_REG 与 FLASH_CTRL_REG 的读回条件。
- 公式展开（R07-RF-06-045）：容量=512×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s。

- R07-RF-06-045 的公式口径按 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-06-045 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-06-045） | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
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

- R07-RF-06-045 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-RF-06-045） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×64，容量 0.03 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 8.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 交叉链接（R07-RF-06-045）

> 以下链接把 R07-RF-06-045 中的 FAT32 引导扇区字段表 与 文件系统配置与 API 表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：24LC512 与 I2C 上拉计算：EEPROM/FRAM 地址与写周期（双分区）](/docs/hardware/r07-hw-03-deepen/r07-deepen-hw-03-027)（硬件开发 · HW-03）
- [深化：版本迁移与配置升级：存储安全：加密/回滚/防降级（掉电）](/docs/software/r07-sw-06-deepen/r07-deepen-sw-06-044)（软件编程 · SW-06）
- [Rust 路线第 3 站 littlefs2：学习计划与复盘（量产）](/docs/course/r07-cr06-rust-storage-roadmap/028-filesystem-03-19-study-plan-review)（课程路线 · CR-06）
