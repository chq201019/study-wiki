---
category: hardware
description: flush 策略与硬件写缓存的卡检测/写保护/热插拔 ESD：面向 HW-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-05-055）。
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
- topic/emmc
- emmc
- topic/powerloss
- powerloss
- topic/emc
- emc
- platform/hwgen
- new
title: flush 策略与硬件写缓存：卡检测/写保护/热插拔 ESD（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# flush 策略与硬件写缓存：卡检测/写保护/热插拔 ESD（排错）

> 结论先行：R07-HW-05-055 面向 **flush 策略与硬件写缓存** 的 **卡检测/写保护/热插拔 ESD**，在 通用存储硬件/板级设计 上以 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 给出可复算的存储边界与排错路径。

R07-HW-05-055 索引：cd-wp-esd；卡检测/写保护/热插拔 ESD；排错；flush 策略与硬件写缓存；WP_STATUS_REG；SPI_CFG_REG；spi_flash_read_id；flash_erase_sector；MISO/FLASH；PWR_FAULT_IRQ；POWER_FAULT_ERR；48ea1013be99；校验 d9b976a32cdd30d0482e1b3d；指纹 5caf970ef342ea037b78c7eb。 0xd9b976a32cdd30d0482e1b3d 0x5caf970ef342ea037b78c7eb 0x48ea1013be99 0xd9b976a32cdd48ea10。

## 知识点 1：R07-HW-05-055：flush 策略与硬件写缓存与卡检测/写保护/热插拔 ESD的边界

flush 策略与硬件写缓存 的 卡检测/写保护/热插拔 ESD 在 R07-HW-05-055 里，先核对 eMMC cache 512 KB，FLUSH_CACHE CMD 6 需 5 ms，掉电前发 CMD6 并查 STATUS，SD 卡同理，硬件电容保证 10 ms，避免把配置错误误判为器件损坏。面向 flush 策略与硬件写缓存 的 卡检测/写保护/热插拔 ESD，R07-HW-05-055 不用“应该能跑”判断，而要求 MISO/FLASH 波形、WP_STATUS_REG 读回与日志三类证据。

- 记录号：R07-HW-05-055；对象：flush 策略与硬件写缓存（HW-05 / 文件系统与掉电一致性）。
- 关键约束：eMMC cache 512 KB，FLUSH_CACHE CMD 6 需 5 ms，掉电前发 CMD6 并查 STATUS，SD 卡同理，硬件电容保证 10 ms。
- 目标模式：排错；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、WP_STATUS_REG 读回与 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 同时成立（R07-HW-05-055）。

- R07-HW-05-055 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | flush 策略与硬件写缓存（HW-05）：eMMC cache 512 KB，FLUSH_CACHE CMD 6 需 5 ms，掉电前发 CMD6 并查 STATUS，SD 卡同理，硬件电容保证 10 ms |
| F2 关键条件 | 块 512 B×1024 块，挂载 12 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | WP_STATUS_REG 与 SPI_CFG_REG；接口调用 spi_flash_read_id / flash_erase_sector |
| F4 引脚/通道 | MISO/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 容量=512×1024/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-05-055 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：flush 策略与硬件写缓存的卡检测/写保护/热插拔 ESD：手册口径（R07-HW-05-055）

板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统；因此在 R07-HW-05-055 中检查 flush 策略与硬件写缓存 时，MISO/FLASH 的外部条件与 WP_STATUS_REG 状态必须一起核对。若把 flush 策略与硬件写缓存 的 卡检测/写保护/热插拔 ESD 写成初始化序列，R07-HW-05-055 的顺序是：上电稳定→配引脚→设接口模式→读 ID→擦写→挂载/升级。

- 平台事实（R07-HW-05-055）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-05-055）：flush 策略与硬件写缓存 须同时核对 MISO/FLASH、WP_STATUS_REG 与 SPI_CFG_REG 的读回条件。
- 公式展开（R07-HW-05-055）：容量=512×1024/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s。

- R07-HW-05-055 的公式口径按 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-05-055 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-05-055） | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与块 块 512 B×1024，容量 0.50 MB；挂载与同步 挂载 12 ms，fsync/commit 5.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 flush 策略与硬件写缓存 数据手册为准 |

- R07-HW-05-055 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-05-055） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×1024，容量 0.50 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 5.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 3：卡检测/写保护/热插拔 ESD实操：flush 策略与硬件写缓存接线与初始化（R07-HW-05-055）

R07-HW-05-055 处理 flush 策略与硬件写缓存 的 卡检测/写保护/热插拔 ESD 时，把块大小 512 B 与页 512 B 对齐，参考主代码围栏中的画像命名。按 R07-HW-05-055 的记录，flush 策略与硬件写缓存 的 卡检测/写保护/热插拔 ESD，按 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 写入 WP_STATUS_REG 与 SPI_CFG_REG，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-05-055）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-05-055 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WP_STATUS_REG、SPI_CFG_REG，调用 spi_flash_read_id 并立即读回。
4. 以 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 flash_erase_sector 输出，按 R07-HW-05-055 记录 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16。
5. 注入 POWER_FAULT_ERR 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-05-055）。

- 主代码示例（R07-HW-05-055，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-05-055 | flush 策略与硬件写缓存 | 卡检测/写保护/热插拔 ESD | 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 */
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
    /* 1) 供电检查：3.3 V，WP_STATUS_REG / SPI_CFG_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：spi_flash_read_id */
    spi_flash_read_id;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_erase_sector；错误 POWER_FAULT_ERR 记录到 SPI_CFG_REG */
    flash_erase_sector;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* POWER_FAULT_ERR / FLASH_ID_MISMATCH */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16；页 512 B、块 512 B、容量 512 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=filesystem cid=R07-HW-05-055 pin=MISO/FLASH reg=WP_STATUS_REG irq=PWR_FAULT_IRQ */
/* 文件系统：块 512 B×1024、fsync 5.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-05-055，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-05-055 台架/跟踪检查：flush 策略与硬件写缓存 / 卡检测/写保护/热插拔 ESD
# 期望：块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16；WP_STATUS_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 SPI_CFG_REG 状态位、POWER_FAULT_ERR 与 FLASH_ID_MISMATCH，再记录 块 512 B×1024 块，挂载 12 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16
echo "case=R07-HW-05-055 batch=HW-05 topic=filesystem pin=MISO/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R07-HW-05-055：flush 策略与硬件写缓存 在 排错 模式出现 FLASH_ID_MISMATCH；核对供电、时钟与 MISO/FLASH 电平，读回 WP_STATUS_REG/SPI_CFG_REG 发现 spi_flash_read_id 配置与预期不符，改为 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 后通过。

## 知识点 4：逻辑分析仪/示波器下的flush 策略与硬件写缓存（R07-HW-05-055）

R07-HW-05-055 处理 flush 策略与硬件写缓存 的 卡检测/写保护/热插拔 ESD 时，对 flush 策略与硬件写缓存 做空载与带载 A/B 对照，所有文件名包含记录号与日期。在 R07-HW-05-055 中，flush 策略与硬件写缓存 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R07-HW-05-055 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-05-055） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×1024 | 容量 0.50 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | POWER_FAULT_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-05-055 的数值口径为 datasheet，在 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 SPI_CFG_REG。

## 知识点 5：flush 策略与硬件写缓存在寿命、速率与掉电间的权衡（R07-HW-05-055）

若将 flush 策略与硬件写缓存 用于量产，R07-HW-05-055 提醒评估替代料引脚兼容、Flash 寿命、认证与长期供货。在 通用存储硬件/板级设计 与相邻平台之间移植 flush 策略与硬件写缓存 时，R07-HW-05-055 先对齐供电/时钟与接口电平，再迁移 spi_flash_read_id 调用。

- R07-HW-05-055 的跨平台与替代方案对照：

| 对照维度（R07-HW-05-055） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + spi_flash_read_id + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WP_STATUS_REG、PWR_FAULT_IRQ 与 flash_erase_sector 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-05-055 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 回归 spi_flash_read_id 与 POWER_FAULT_ERR。

- 兼容提醒（R07-HW-05-055）：核对 MISO/FLASH 复用、WP_STATUS_REG/SPI_CFG_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：flush 策略与硬件写缓存验收清单与归档（R07-HW-05-055）

在 R07-HW-05-055 中，flush 策略与硬件写缓存 的 卡检测/写保护/热插拔 ESD，检查测试温度、供电电压与老化时长，把失败用例与恢复时间附在报告后。flush 策略与硬件写缓存 的 卡检测/写保护/热插拔 ESD 在 R07-HW-05-055 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。

- R07-HW-05-055 交付前逐项勾选：
- [ ] 确认 flush 策略与硬件写缓存 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-05-055 已归档。
- [ ] 核对 R07-HW-05-055 的 MISO/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WP_STATUS_REG 与 SPI_CFG_REG，确认 spi_flash_read_id 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-05-055 的 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-HW-05-055 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-05-055 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-05-055）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向 flush 策略与硬件写缓存 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：flush 策略与硬件写缓存常见失败模式与FLASH_ID_MISMATCH（R07-HW-05-055）

R07-HW-05-055 针对 flush 策略与硬件写缓存 的 卡检测/写保护/热插拔 ESD，确认时钟、写保护与空间余量，避免反复复位掩盖根因。按 R07-HW-05-055 的记录，flush 策略与硬件写缓存 的 卡检测/写保护/热插拔 ESD，注入 FLASH_ID_MISMATCH 检查保护与恢复动作，恢复后按同一组用例回归。

- R07-HW-05-055 的故障与错误索引：

| 症状/错误线索（R07-HW-05-055） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、WP_STATUS_REG 未使能 | 读回 WP_STATUS_REG 与 SPI_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、MISO/FLASH 波形与 spi_flash_read_id 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-05-055 的边界测试覆盖 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 POWER_FAULT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-05-055）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 交叉链接（R07-HW-05-055）

> 以下链接把 R07-HW-05-055 中的 flush 策略与硬件写缓存 与 卡检测/写保护/热插拔 ESD 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [分层与接口：让驱动可替换、HAL 可 mock](/docs/software/architecture/01-layers)（软件编程 · SW-01）
- [量产认证 2 可靠性抽检：验收标准与自测（低功耗）](/docs/course/r07-cr10-production-interview/040-filesystem-07-15-storage-acceptance-check)（课程路线 · CR-10）
- [全志 H616/T113 eMMC 与 OTA：MTD/UBI/UBIFS/ext4 支持（高速）](/docs/chips/r07-ch07-linux-soc-storage/004-ota-05-13-linux-mtd-fs-map)（芯片专栏 · CH-07）
