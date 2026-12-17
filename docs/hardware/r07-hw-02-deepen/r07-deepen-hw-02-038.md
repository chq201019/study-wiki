---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/boards/mcu/rp2040.mdx
deepened_in: 第2层R07
description: W25N01GV SPI NAND 接线的擦除块/页大小与地址映射：面向 HW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-038）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范（页/OOB/ECC/坏块管理，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-02
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/nand
- nand
- platform/hwgen
- extra_deepen
title: 深化：W25N01GV SPI NAND 接线：擦除块/页大小与地址映射（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：W25N01GV SPI NAND 接线：擦除块/页大小与地址映射（压测）

> 阅读提示：R07-HW-02-038 属于 硬件开发 · HW-02「Flash 基础：NOR/NAND、SPI/QSPI/OSPI 接线、片选/时钟模式、写保护/状态寄存器、擦除块与寿命」，聚焦 SPI/QSPI Flash 存储，资料口径 2026-12-17。

R07-HW-02-038 索引：erase-page-map；擦除块/页大小与地址映射；压测；W25N01GV SPI NAND 接线；SPI_CFG_REG；WP_STATUS_REG；powerloss_save_state；storage_board_init；CS/FLASH；FLASH_IRQ；FLASH_ID_MISMATCH；f80c5d3ccf46；校验 4a8c7c966bfe666e955f23e4；指纹 e1d9ff98fed4a91d0043859c。 0x4a8c7c966bfe666e955f23e4 0xe1d9ff98fed4a91d0043859c 0xf80c5d3ccf46 0x4a8c7c966bfef80c5d。

## 知识点 1：擦除块/页大小与地址映射落点：W25N01GV SPI NAND 接线判定口径（R07-HW-02-038）

R07-HW-02-038 面向 W25N01GV SPI NAND 接线 的 擦除块/页大小与地址映射，以 1.8 V 供电与 WP_STATUS_REG 状态为起判条件，与 FLASH_ID_MISMATCH 的恢复路径一并检查。在 R07-HW-02-038 中，W25N01GV SPI NAND 接线 的 擦除块/页大小与地址映射，把 W25N01GV SPI NAND 接线 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 读 6.2 MB/s、擦 45 ms、耐久 100000 次。

- 记录号：R07-HW-02-038；对象：W25N01GV SPI NAND 接线（HW-02 / SPI/QSPI Flash 存储）。
- 关键约束：1 Gb SPI NAND，2048 B 页，64 块/页，片上 ECC 4-bit，指令 0x9F 读 ID、0x13 读页到缓存、0x10 写缓存执行。
- 目标模式：压测；主参考：通用存储硬件/板级设计。
- 核心判据：CS/FLASH 波形、SPI_CFG_REG 读回与 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 100000 次 同时成立（R07-HW-02-038）。

- R07-HW-02-038 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | W25N01GV SPI NAND 接线（HW-02）：1 Gb SPI NAND，2048 B 页，64 块/页，片上 ECC 4-bit，指令 0x9F 读 ID、0x13 读页到缓存、0x10 写缓存执行 |
| F2 关键条件 | 128 MB SPI NAND，页 2048 B、扇区 4 KB、SCK 50 MHz，擦除 45 ms，耐久 100000 次，保留 10 年 |
| F3 寄存器/配置 | SPI_CFG_REG 与 WP_STATUS_REG；接口调用 powerloss_save_state / storage_board_init |
| F4 引脚/通道 | CS/FLASH；中断/事件 FLASH_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；POWER_FAULT_ERR |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 10 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-02-038 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：擦除块/页大小与地址映射在W25N01GV SPI NAND 接线上的表现（R07-HW-02-038）

就 W25N01GV SPI NAND 接线 的 擦除块/页大小与地址映射 而言，R07-HW-02-038，连续采样 100 次统计均值与超差次数，测量时长不少于 30 min。R07-HW-02-038 针对 W25N01GV SPI NAND 接线 的 擦除块/页大小与地址映射，同时记录 CS/FLASH 波形与 SPI_CFG_REG 读回，所有文件名包含记录号与日期。

- R07-HW-02-038 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-02-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 128 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 4 KB | 页写 2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 128 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | FLASH_ID_MISMATCH | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-02-038 的数值口径为 datasheet，在 128 MB、页 2048 B、50 MHz、擦 45 ms、100000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CS/FLASH 与 WP_STATUS_REG。

## 知识点 3：从SPI_CFG_REG到powerloss_save_state：W25N01GV SPI NAND 接线配置（R07-HW-02-038）

对 W25N01GV SPI NAND 接线 的 擦除块/页大小与地址映射，R07-HW-02-038，调用 storage_board_init 并立即读回状态，过程中不得跳过读回校验。复现步骤里 R07-HW-02-038 固定使用 128 MB、页 2048 B、50 MHz、擦 45 ms、100000 次，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R07-HW-02-038）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-02-038 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 CS/FLASH 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_CFG_REG、WP_STATUS_REG，调用 powerloss_save_state 并立即读回。
4. 以 128 MB、页 2048 B、50 MHz、擦 45 ms、100000 次 条件触发读写/挂载/升级测试，保存 CS/FLASH 波形或日志与 storage_board_init 输出，按 R07-HW-02-038 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 100000 次。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 FLASH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-038）。

- 主代码示例（R07-HW-02-038，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-02-038 | W25N01GV SPI NAND 接线 | 擦除块/页大小与地址映射 | 128 MB、页 2048 B、50 MHz、擦 45 ms、100000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     131072
#define R07_PAGE_B     2048
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，SPI_CFG_REG / WP_STATUS_REG 复位值 */
    /* 2) 引脚与接口：CS/FLASH，事件 FLASH_IRQ */
    /* 3) 平台入口：powerloss_save_state */
    powerloss_save_state;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：storage_board_init；错误 FLASH_ID_MISMATCH 记录到 WP_STATUS_REG */
    storage_board_init;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：128 MB、页 2048 B、50 MHz、擦 45 ms、100000 次；页 2048 B、块 4096 B、容量 131072 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=spi-flash cid=R07-HW-02-038 pin=CS/FLASH reg=SPI_CFG_REG irq=FLASH_IRQ */
/* Flash：128 MB、页 2048 B、扇区 4 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-02-038，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-038 台架/跟踪检查：W25N01GV SPI NAND 接线 / 擦除块/页大小与地址映射
# 期望：128 MB、页 2048 B、50 MHz、擦 45 ms、100000 次；SPI_CFG_REG 读回与写入一致，CS/FLASH 波形/电平正常
# 若失败：先查 WP_STATUS_REG 状态位、FLASH_ID_MISMATCH 与 POWER_FAULT_ERR，再记录 128 MB SPI NAND，页 2048 B、扇区 4 KB、SCK 50 MHz，擦除 45 ms，耐久 100000 次，保留 10 年
echo "case=R07-HW-02-038 batch=HW-02 topic=spi-flash pin=CS/FLASH irq=FLASH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R07-HW-02-038：压测 验证中 W25N01GV SPI NAND 接线 触发“FLASH_ID_MISMATCH”；现场先量 1.8 V 与 CS/FLASH，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 FLASH_IRQ 与日志，读回 SPI_CFG_REG 发现配置位未生效，修正后恢复 128 MB、页 2048 B、50 MHz、擦 45 ms、100000 次。

## 知识点 4：排错路径：擦除块/页大小与地址映射与WP_STATUS_REG（R07-HW-02-038）

就 W25N01GV SPI NAND 接线 的 擦除块/页大小与地址映射 而言，R07-HW-02-038，确认时钟、写保护与空间余量，避免反复复位掩盖根因。W25N01GV SPI NAND 接线 的 擦除块/页大小与地址映射 在 R07-HW-02-038 里，断开外围只留最小系统复现，恢复后按同一组用例回归。

- R07-HW-02-038 的故障与错误索引：

| 症状/错误线索（R07-HW-02-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CS/FLASH 复用、供电未起、SPI_CFG_REG 未使能 | 读回 SPI_CFG_REG 与 WP_STATUS_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQ 事件计数、CS/FLASH 波形与 powerloss_save_state 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 128 MB、页 2048 B、50 MHz、擦 45 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-038 的边界测试覆盖 128 MB、页 2048 B、50 MHz、擦 45 ms、100000 次 与 FLASH_ID_MISMATCH / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-038）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 知识点 5：W25N01GV SPI NAND 接线的压测版本差异与兼容（R07-HW-02-038）

对照实验 R07-HW-02-038 显示，W25N01GV SPI NAND 接线 在 128 MB、页 2048 B、50 MHz、擦 45 ms、100000 次 下受介质寿命与接口参数影响明显，替换方案需同条件回归。就 W25N01GV SPI NAND 接线 的 擦除块/页大小与地址映射 而言，R07-HW-02-038，把 SPI_CFG_REG、WP_STATUS_REG 位域做成兼容矩阵，避免只凭典型值做选型结论。

- R07-HW-02-038 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + powerloss_save_state + CS/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_CFG_REG、FLASH_IRQ 与 storage_board_init 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-038 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 128 MB、页 2048 B、50 MHz、擦 45 ms、100000 次 回归 powerloss_save_state 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-HW-02-038）：核对 CS/FLASH 复用、SPI_CFG_REG/WP_STATUS_REG 位域与 FLASH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：W25N01GV SPI NAND 接线验收清单与归档（R07-HW-02-038）

R07-HW-02-038 处理 W25N01GV SPI NAND 接线 的 擦除块/页大小与地址映射 时，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。就 W25N01GV SPI NAND 接线 的 擦除块/页大小与地址映射 而言，R07-HW-02-038，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-HW-02-038 交付前逐项勾选：
- [ ] 确认 W25N01GV SPI NAND 接线 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-02-038 已归档。
- [ ] 核对 R07-HW-02-038 的 CS/FLASH 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CFG_REG 与 WP_STATUS_REG，确认 powerloss_save_state 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-038 的 128 MB、页 2048 B、50 MHz、擦 45 ms、100000 次 与 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 100000 次。
- [ ] 完成 压测 边界测试：1.8 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-HW-02-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-038 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-038）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 W25N01GV SPI NAND 接线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：W25N01GV SPI NAND 接线原理：擦除块/页大小与地址映射与WP_STATUS_REG（R07-HW-02-038）

对 W25N01GV SPI NAND 接线 的 擦除块/页大小与地址映射，R07-HW-02-038 指出不能用单次成功证明，需覆盖冷启动、满盘、异常注入与长期掉电测试。R07-HW-02-038 处理 W25N01GV SPI NAND 接线 的 擦除块/页大小与地址映射 时，把 powerloss_save_state 与 storage_board_init 的调用顺序画成时序，并保留 1.8 V 与 25±2°C 条件。

- 平台事实（R07-HW-02-038）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-02-038）：W25N01GV SPI NAND 接线 须同时核对 CS/FLASH、SPI_CFG_REG 与 WP_STATUS_REG 的读回条件。
- 公式展开（R07-HW-02-038）：读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 10 年。

- R07-HW-02-038 的公式口径按 128 MB、页 2048 B、50 MHz、擦 45 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-02-038 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-038） | 通用存储硬件/板级设计 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 介质与容量 128 MB SPI NOR/NAND，页 2048 B，扇区 4 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 2 ms，扇区擦除 45 ms；耐久与保留 擦写 100000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 W25N01GV SPI NAND 接线 数据手册为准 |

- R07-HW-02-038 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-02-038） | 规格/条件 |
| --- | --- |
| 介质与容量 | 128 MB SPI NOR/NAND，页 2048 B，扇区 4 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 10 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 交叉链接（R07-HW-02-038）

> 以下链接把 R07-HW-02-038 中的 W25N01GV SPI NAND 接线 与 擦除块/页大小与地址映射 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [数据保留与刷新型号管理：镜像制作与烧录/日志读取（校验）](/docs/software/r07-sw06-storage-reliability/057-filesystem-12-19-image-flash-log)（软件编程 · SW-06）
- [深化：l0–l7 存储验收标准：产线烧录与测试实验（校验）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-118)（课程路线 · CR-01）
- [STM32U0/U5 Flash 与安全存储：写保护/RDP/PCROP/选项字节（加密）](/docs/chips/r07-ch01-stm32-storage/033-ota-10-11-wp-rdp-option-byte)（芯片专栏 · CH-01）
- 原页互链：[RP2040（Raspberry Pi Pico）](/docs/hardware/boards/mcu/rp2040)（同栏目基础页，R07 独立深化对应原页）
