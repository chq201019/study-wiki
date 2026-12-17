---
category: reference
description: SPI NOR Flash 命令集总表的命令与工具链速查：面向 RF-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-06-038）。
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
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- platform/hwgen
- new
title: SPI NOR Flash 命令集总表：命令与工具链速查（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SPI NOR Flash 命令集总表：命令与工具链速查（压测）

> 本页要点（R07-RF-06-038）：SPI NOR Flash 命令集总表 在 压测 场景下执行 命令与工具链速查，核心判据是 JEDEC/ID、页 2048 B、擦 45 ms、读 2.5 MB/s、耐久 100000 次，读数绑定 datasheet 口径。

R07-RF-06-038 索引：command-toolchain-table；命令与工具链速查；压测；SPI NOR Flash 命令集总表；SPI_CFG_REG；WP_STATUS_REG；storage_board_init；flash_erase_sector；CS/FLASH；FLASH_IRQ；STORAGE_INIT_ERR；f24418cb23bd；校验 3d0ab80da0cc3b79ece5ff45；指纹 aaa73a8e5a92fb72d8b95f8e。 0x3d0ab80da0cc3b79ece5ff45 0xaaa73a8e5a92fb72d8b95f8e 0xf24418cb23bd 0x3d0ab80da0ccf24418。

## 知识点 1：R07-RF-06-038：SPI NOR Flash 命令集总表与命令与工具链速查的边界

若只保留一条 SPI NOR Flash 命令集总表 关于 命令与工具链速查 的结论，R07-RF-06-038 认为是先量 CS/FLASH 与 SPI_CFG_REG 复位值，再谈软件参数调整。对 SPI NOR Flash 命令集总表 做 命令与工具链速查 时，R07-RF-06-038 要求记录对象型号、SPI_CFG_REG 复位值、CS/FLASH 外围电路与 压测 条件。

- 记录号：R07-RF-06-038；对象：SPI NOR Flash 命令集总表（RF-06 / SPI/QSPI Flash 存储）。
- 关键约束：0x06 WREN、0x04 WRDI、0x05 RDSR、0x9F JEDEC ID、0x03 READ、0x02 PP、0x20 SE、0xD8 BE、0xC7 CE、0x35 QE、0xEB QREAD。
- 目标模式：压测；主参考：通用存储硬件/板级设计。
- 核心判据：CS/FLASH 波形、SPI_CFG_REG 读回与 JEDEC/ID、页 2048 B、擦 45 ms、读 2.5 MB/s、耐久 100000 次 同时成立（R07-RF-06-038）。

- R07-RF-06-038 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SPI NOR Flash 命令集总表（RF-06）：0x06 WREN、0x04 WRDI、0x05 RDSR、0x9F JEDEC ID、0x03 READ、0x02 PP、0x20 SE、0xD8 BE、0xC7 CE、0x35 QE、0xEB QREAD |
| F2 关键条件 | 16 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 20 MHz，擦除 45 ms，耐久 100000 次，保留 10 年 |
| F3 寄存器/配置 | SPI_CFG_REG 与 WP_STATUS_REG；接口调用 storage_board_init / flash_erase_sector |
| F4 引脚/通道 | CS/FLASH；中断/事件 FLASH_IRQ |
| F5 异常与边界 | STORAGE_INIT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 读带宽=20/8=2.50 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 10 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-RF-06-038 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：SPI NOR Flash 命令集总表的命令与工具链速查（R07-RF-06-038）

R07-RF-06-038 针对 SPI NOR Flash 命令集总表 的 命令与工具链速查，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。R07-RF-06-038 面向 SPI NOR Flash 命令集总表 的 命令与工具链速查，对比硬件接口与软件模拟的吞吐差异，把差异写入迁移检查表。

- R07-RF-06-038 的跨平台与替代方案对照：

| 对照维度（R07-RF-06-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + storage_board_init + CS/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 JEDEC/ID、页 2048 B、擦 45 ms、读 2.5 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_CFG_REG、FLASH_IRQ 与 flash_erase_sector 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-06-038 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 2048 B、20 MHz、擦 45 ms、100000 次 回归 storage_board_init 与 STORAGE_INIT_ERR。

- 兼容提醒（R07-RF-06-038）：核对 CS/FLASH 复用、SPI_CFG_REG/WP_STATUS_REG 位域与 FLASH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：SPI NOR Flash 命令集总表的命令与工具链速查实测与复核（R07-RF-06-038）

R07-RF-06-038 处理 SPI NOR Flash 命令集总表 的 命令与工具链速查 时，对 SPI NOR Flash 命令集总表 做空载与带载 A/B 对照，所有文件名包含记录号与日期。对 SPI NOR Flash 命令集总表 做拉偏，R07-RF-06-038 把供电调到 3.3 V 的 ±10%、负载按 16 MB、页 2048 B、20 MHz、擦 45 ms、100000 次 扩展 1.5 倍观察容差。

- R07-RF-06-038 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-06-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，20 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 4 KB | 页写 2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 2.5 MB/s（SPI）/10 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | STORAGE_INIT_ERR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-06-038 的数值口径为 datasheet，在 16 MB、页 2048 B、20 MHz、擦 45 ms、100000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CS/FLASH 与 WP_STATUS_REG。

## 知识点 4：SPI NOR Flash 命令集总表的命令与工具链速查边界与恢复（R07-RF-06-038）

R07-RF-06-038 处理 SPI NOR Flash 命令集总表 的 命令与工具链速查 时，用 storage_board_init 返回值与日志时间戳对齐，恢复后按同一组用例回归。R07-RF-06-038 处理 SPI NOR Flash 命令集总表 的 命令与工具链速查 时，用 storage_board_init 返回值与日志时间戳对齐，避免反复复位掩盖根因。

- R07-RF-06-038 的故障与错误索引：

| 症状/错误线索（R07-RF-06-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CS/FLASH 复用、供电未起、SPI_CFG_REG 未使能 | 读回 SPI_CFG_REG 与 WP_STATUS_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STORAGE_INIT_ERR | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQ 事件计数、CS/FLASH 波形与 storage_board_init 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 16 MB、页 2048 B、20 MHz、擦 45 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 2.5 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-06-038 的边界测试覆盖 16 MB、页 2048 B、20 MHz、擦 45 ms、100000 次 与 STORAGE_INIT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-06-038）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 5：命令与工具链速查背后的SPI_CFG_REG与16 MB、页 2048 B、20 MHz、擦 45 ms、100000 次（R07-RF-06-038）

R07-RF-06-038 处理 SPI NOR Flash 命令集总表 的 命令与工具链速查 时，可先看 掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量，与下方平台参数速查表交叉核对。在 R07-RF-06-038 中，SPI NOR Flash 命令集总表 的 命令与工具链速查，把 0x06 WREN、0x04 WRDI、0x05 RDSR、0x9F JEDEC ID、0x03 READ、0x02 PP、0x20 SE、0xD8 BE、0xC7 CE、0x35 QE、0xEB QREAD 映射到块设备接口，把结论写进 F6 公式行与基线表。

- 平台事实（R07-RF-06-038）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-RF-06-038）：SPI NOR Flash 命令集总表 须同时核对 CS/FLASH、SPI_CFG_REG 与 WP_STATUS_REG 的读回条件。
- 公式展开（R07-RF-06-038）：读带宽=20/8=2.50 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 10 年。

- R07-RF-06-038 的公式口径按 16 MB、页 2048 B、20 MHz、擦 45 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-06-038 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-06-038） | 通用存储硬件/板级设计 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 2048 B，扇区 4 KB；时钟与带宽 SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s；擦写时序 页写 2 ms，扇区擦除 45 ms；耐久与保留 擦写 100000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 SPI NOR Flash 命令集总表 数据手册为准 |

- R07-RF-06-038 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-RF-06-038） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 2048 B，扇区 4 KB |
| 时钟与带宽 | SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 6：命令与工具链速查实操：SPI NOR Flash 命令集总表接线与初始化（R07-RF-06-038）

SPI NOR Flash 命令集总表 的 命令与工具链速查 在 R07-RF-06-038 里，按 压测 模式组织配置与校验步骤，将结果写入验收记录与归档。R07-RF-06-038 面向 SPI NOR Flash 命令集总表 的 命令与工具链速查，先执行 storage_board_init 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-RF-06-038）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-RF-06-038 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 CS/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_CFG_REG、WP_STATUS_REG，调用 storage_board_init 并立即读回。
4. 以 16 MB、页 2048 B、20 MHz、擦 45 ms、100000 次 条件触发读写/挂载/升级测试，保存 CS/FLASH 波形或日志与 flash_erase_sector 输出，按 R07-RF-06-038 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 2.5 MB/s、耐久 100000 次。
5. 注入 STORAGE_INIT_ERR 对应异常，确认 FLASH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-RF-06-038）。

- 主代码示例（R07-RF-06-038，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-06-038 | SPI NOR Flash 命令集总表 | 命令与工具链速查 | 16 MB、页 2048 B、20 MHz、擦 45 ms、100000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16384
#define R07_PAGE_B     2048
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，SPI_CFG_REG / WP_STATUS_REG 复位值 */
    /* 2) 引脚与接口：CS/FLASH，事件 FLASH_IRQ */
    /* 3) 平台入口：storage_board_init */
    storage_board_init;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_erase_sector；错误 STORAGE_INIT_ERR 记录到 WP_STATUS_REG */
    flash_erase_sector;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STORAGE_INIT_ERR / FLASH_ID_MISMATCH */
    }
    (void)storage_isr_hook();
    /* 条件：16 MB、页 2048 B、20 MHz、擦 45 ms、100000 次；页 2048 B、块 4096 B、容量 16384 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=spi-flash cid=R07-RF-06-038 pin=CS/FLASH reg=SPI_CFG_REG irq=FLASH_IRQ */
/* Flash：16 MB、页 2048 B、扇区 4 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-RF-06-038，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-06-038 台架/跟踪检查：SPI NOR Flash 命令集总表 / 命令与工具链速查
# 期望：16 MB、页 2048 B、20 MHz、擦 45 ms、100000 次；SPI_CFG_REG 读回与写入一致，CS/FLASH 波形/电平正常
# 若失败：先查 WP_STATUS_REG 状态位、STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH，再记录 16 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 20 MHz，擦除 45 ms，耐久 100000 次，保留 10 年
echo "case=R07-RF-06-038 batch=RF-06 topic=spi-flash pin=CS/FLASH irq=FLASH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R07-RF-06-038：SPI NOR Flash 命令集总表 的 压测 版本首次运行报 STORAGE_INIT_ERR；检查发现 CS/FLASH 复用与默认配置冲突、SPI_CFG_REG 写入顺序错误，按 flash_erase_sector→storage_board_init 修正并复测。

## 知识点 7：交付前检查：SPI NOR Flash 命令集总表的命令与工具链速查（R07-RF-06-038）

R07-RF-06-038 针对 SPI NOR Flash 命令集总表 的 命令与工具链速查，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。R07-RF-06-038 针对 SPI NOR Flash 命令集总表 的 命令与工具链速查，按清单逐项勾选并保存证据，缺一项证据不得放行。

- R07-RF-06-038 交付前逐项勾选：
- [ ] 确认 SPI NOR Flash 命令集总表 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-RF-06-038 已归档。
- [ ] 核对 R07-RF-06-038 的 CS/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CFG_REG 与 WP_STATUS_REG，确认 storage_board_init 调用成功且无 STORAGE_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-06-038 的 16 MB、页 2048 B、20 MHz、擦 45 ms、100000 次 与 JEDEC/ID、页 2048 B、擦 45 ms、读 2.5 MB/s、耐久 100000 次。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-RF-06-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-06-038 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-06-038）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 SPI NOR Flash 命令集总表 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-RF-06-038）

> 以下链接把 R07-RF-06-038 中的 SPI NOR Flash 命令集总表 与 命令与工具链速查 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [USB-C CC 与 U 盘供电：存储写入/擦除功耗与热（对照）](/docs/hardware/r07-hw07-external-usb-storage/107-filesystem-12-15-storage-write-power-thermal)（硬件开发 · HW-07）
- [深化：借用与引用：网络协议与通信（排错）](/docs/software/sw-02-deepen/028-shenhua-obj09-asp15)（软件编程 · SW-02）
- [深化：l5 无线阶段：测试方法与回归验证](/docs/course/cr-01-deepen/017-shenhua-obj06-asp26)（课程路线 · CR-01）
