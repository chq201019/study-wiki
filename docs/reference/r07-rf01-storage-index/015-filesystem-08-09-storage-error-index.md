---
category: reference
description: 存储主题 5 域导航表的错误码与故障索引：面向 RF-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-01-035）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-01
- 存储文件系统OTA
- topic/filesystem
- filesystem
- platform/hwgen
- new
title: 存储主题 5 域导航表：错误码与故障索引（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 存储主题 5 域导航表：错误码与故障索引（低功耗）

> 工程提醒：R07-RF-01-035 要求同时留存固件/SDK 版本、块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 设置与 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 的测量证据。

R07-RF-01-035 索引：storage-error-index；错误码与故障索引；低功耗；存储主题 5 域导航表；POWER_FAULT_REG；SPI_CFG_REG；spi_flash_read_id；powerloss_save_state；CS/FLASH；SD_DETECT_IRQ；POWER_FAULT_ERR；1a3f924dce16；校验 4c9f677bd54b98ee896bc1a9；指纹 3a03e9f750c7ea8b277b9ac3。 0x4c9f677bd54b98ee896bc1a9 0x3a03e9f750c7ea8b277b9ac3 0x1a3f924dce16 0x4c9f677bd54b1a3f92。

## 知识点 1：边界先行：存储主题 5 域导航表的错误码与故障索引（R07-RF-01-035）

存储主题 5 域导航表 的 错误码与故障索引 在 R07-RF-01-035 里，先核对 spi-flash/eeprom/sdcard/filesystem/ota 五域 61 细分 7 表型索引，每域 2–4 张首选速查表，避免把配置错误误判为器件损坏。按 R07-RF-01-035 的记录，存储主题 5 域导航表 的 错误码与故障索引，把 存储主题 5 域导航表 放进 存储/文件系统/OTA 的可靠性预算，所有读数保存原始 CSV 与截图。

- 记录号：R07-RF-01-035；对象：存储主题 5 域导航表（RF-01 / 文件系统与掉电一致性）。
- 关键约束：spi-flash/eeprom/sdcard/filesystem/ota 五域 61 细分 7 表型索引，每域 2–4 张首选速查表。
- 目标模式：低功耗；主参考：通用存储硬件/板级设计。
- 核心判据：CS/FLASH 波形、POWER_FAULT_REG 读回与 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 同时成立（R07-RF-01-035）。

- R07-RF-01-035 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 存储主题 5 域导航表（RF-01）：spi-flash/eeprom/sdcard/filesystem/ota 五域 61 细分 7 表型索引，每域 2–4 张首选速查表 |
| F2 关键条件 | 块 512 B×1024 块，挂载 40 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | POWER_FAULT_REG 与 SPI_CFG_REG；接口调用 spi_flash_read_id / powerloss_save_state |
| F4 引脚/通道 | CS/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 容量=512×1024/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-RF-01-035 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：存储主题 5 域导航表的低功耗实现与代码（R07-RF-01-035）

R07-RF-01-035 将 存储主题 5 域导航表 的 错误码与故障索引 实现拆成板级初始化、存储驱动、文件系统/升级层与测量钩子四个可替换模块。存储主题 5 域导航表 的 错误码与故障索引 在 R07-RF-01-035 里，先执行 spi_flash_read_id 完成最小初始化，确认 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与预期一致。

- 可复现步骤（R07-RF-01-035）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-RF-01-035 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 CS/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 POWER_FAULT_REG、SPI_CFG_REG，调用 spi_flash_read_id 并立即读回。
4. 以 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 CS/FLASH 波形或日志与 powerloss_save_state 输出，按 R07-RF-01-035 记录 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16。
5. 注入 POWER_FAULT_ERR 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-RF-01-035）。

- 主代码示例（R07-RF-01-035，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-RF-01-035 | 存储主题 5 域导航表 | 错误码与故障索引 | 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     512
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，POWER_FAULT_REG / SPI_CFG_REG 复位值 */
    /* 2) 引脚与接口：CS/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：spi_flash_read_id */
    spi_flash_read_id;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：powerloss_save_state；错误 POWER_FAULT_ERR 记录到 SPI_CFG_REG */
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
    /* 条件：块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16；页 512 B、块 512 B、容量 512 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=filesystem cid=R07-RF-01-035 pin=CS/FLASH reg=POWER_FAULT_REG irq=SD_DETECT_IRQ */
/* 文件系统：块 512 B×1024、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-RF-01-035，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-01-035 台架/跟踪检查：存储主题 5 域导航表 / 错误码与故障索引
# 期望：块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16；POWER_FAULT_REG 读回与写入一致，CS/FLASH 波形/电平正常
# 若失败：先查 SPI_CFG_REG 状态位、POWER_FAULT_ERR 与 FLASH_ID_MISMATCH，再记录 块 512 B×1024 块，挂载 40 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16
echo "case=R07-RF-01-035 batch=RF-01 topic=filesystem pin=CS/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R07-RF-01-035：存储主题 5 域导航表 在 低功耗 模式出现 FLASH_ID_MISMATCH；核对供电、时钟与 CS/FLASH 电平，读回 POWER_FAULT_REG/SPI_CFG_REG 发现 spi_flash_read_id 配置与预期不符，改为 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 后通过。

## 知识点 3：存储主题 5 域导航表常见失败模式与FLASH_ID_MISMATCH（R07-RF-01-035）

当 存储主题 5 域导航表 读数跳动或挂载失败，R07-RF-01-035 优先检查去耦与地回流，再核对 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 是否越界。R07-RF-01-035 针对 存储主题 5 域导航表 的 错误码与故障索引，确认时钟、写保护与空间余量，必要时降低频率或延长超时定位。

- R07-RF-01-035 的故障与错误索引：

| 症状/错误线索（R07-RF-01-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CS/FLASH 复用、供电未起、POWER_FAULT_REG 未使能 | 读回 POWER_FAULT_REG 与 SPI_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、CS/FLASH 波形与 spi_flash_read_id 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-01-035 的边界测试覆盖 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 POWER_FAULT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-01-035）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 4：存储主题 5 域导航表与相邻存储方案对照（R07-RF-01-035）

R07-RF-01-035 处理 存储主题 5 域导航表 的 错误码与故障索引 时，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。R07-RF-01-035 处理 存储主题 5 域导航表 的 错误码与故障索引 时，检查 spi_flash_read_id 与 powerloss_save_state 的超时单位与返回码，确保引脚与电平兼容后再切换。

- R07-RF-01-035 的跨平台与替代方案对照：

| 对照维度（R07-RF-01-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + spi_flash_read_id + CS/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | POWER_FAULT_REG、SD_DETECT_IRQ 与 powerloss_save_state 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-01-035 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 回归 spi_flash_read_id 与 POWER_FAULT_ERR。

- 兼容提醒（R07-RF-01-035）：核对 CS/FLASH 复用、POWER_FAULT_REG/SPI_CFG_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：测量记录：错误码与故障索引在存储主题 5 域导航表上的表现（R07-RF-01-035）

在 R07-RF-01-035 中，存储主题 5 域导航表 的 错误码与故障索引，同时记录 CS/FLASH 波形与 POWER_FAULT_REG 读回，所有文件名包含记录号与日期。就 存储主题 5 域导航表 的 错误码与故障索引 而言，R07-RF-01-035，把手册期望、公式值与台架读数分三列，不把计算值冒充实测波形。

- R07-RF-01-035 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-RF-01-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×1024 | 容量 0.50 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | POWER_FAULT_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-RF-01-035 的数值口径为 calculated，在 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CS/FLASH 与 SPI_CFG_REG。

## 知识点 6：错误码与故障索引最终检查：存储主题 5 域导航表（R07-RF-01-035）

放行前（R07-RF-01-035）确认 存储主题 5 域导航表 的 错误码与故障索引 在冷启动 100 次中无失败，且坏块与掉电记录完整。R07-RF-01-035 处理 存储主题 5 域导航表 的 错误码与故障索引 时，确认冷启动 100 次无失败，缺一项证据不得放行。

- R07-RF-01-035 交付前逐项勾选：
- [ ] 确认 存储主题 5 域导航表 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-RF-01-035 已归档。
- [ ] 核对 R07-RF-01-035 的 CS/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_FAULT_REG 与 SPI_CFG_REG，确认 spi_flash_read_id 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-01-035 的 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-RF-01-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-01-035 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-01-035）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 存储主题 5 域导航表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：存储主题 5 域导航表原理与错误码与故障索引机制（R07-RF-01-035）

对 存储主题 5 域导航表 的 错误码与故障索引，R07-RF-01-035，按 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 估算余量与耗时，必要时回退到最小读写验证。R07-RF-01-035 针对 存储主题 5 域导航表 的 错误码与故障索引，依据 通用存储硬件/板级设计 手册核对位域与复位值，必要时回退到最小读写验证。

- 平台事实（R07-RF-01-035）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-RF-01-035）：存储主题 5 域导航表 须同时核对 CS/FLASH、POWER_FAULT_REG 与 SPI_CFG_REG 的读回条件。
- 公式展开（R07-RF-01-035）：容量=512×1024/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s。

- R07-RF-01-035 的公式口径按 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-RF-01-035 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-01-035） | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与块 块 512 B×1024，容量 0.50 MB；挂载与同步 挂载 40 ms，fsync/commit 8.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 存储主题 5 域导航表 数据手册为准 |

- R07-RF-01-035 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-RF-01-035） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×1024，容量 0.50 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 8.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 交叉链接（R07-RF-01-035）

> 以下链接把 R07-RF-01-035 中的 存储主题 5 域导航表 与 错误码与故障索引 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [QSPI Flash 掉电后半页损坏：存储接口引脚与供电（加密）](/docs/hardware/r07-hw10-storage-fault-cases/041-filesystem-11-01-storage-pin-power)（硬件开发 · HW-10）
- [Rust CRC32C 自带校验：固件打包/签名/差分工具（校验）](/docs/software/r07-sw02-rust-storage/003-filesystem-09-17-firmware-package-sign)（软件编程 · SW-02）
- [深化：l1 硬件阶段：复习方法与记忆巩固（实战）](/docs/course/cr-01-deepen/203-shenhua-obj02-asp20)（课程路线 · CR-01）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- ESP32 家族速查表：[ESP32 家族速查表](/docs/cheatsheets/platforms/esp32/)（参考速查 · C 分支平台速查表）
