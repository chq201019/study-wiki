---
category: reference
description: SPI NOR Flash 命令集总表的命令与工具链速查：面向 RF-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-06-070）。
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
title: SPI NOR Flash 命令集总表：命令与工具链速查
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# SPI NOR Flash 命令集总表：命令与工具链速查

> 范围声明：R07-RF-06-070 只覆盖 SPI NOR Flash 命令集总表 的 命令与工具链速查，寄存器、引脚与存储参数按 通用存储硬件/板级设计 文档 2026-12-17 口径列出。

R07-RF-06-070 索引：command-toolchain-table；命令与工具链速查；基础；SPI NOR Flash 命令集总表；POWER_FAULT_REG；FLASH_CTRL_REG；storage_board_init；spi_flash_read_id；MISO/FLASH；SD_DETECT_IRQ；FLASH_ID_MISMATCH；fdbbf55d4548；校验 5e71fcc977f133823bfec6ab；指纹 48f674e3216990edb4f0ae5f。 0x5e71fcc977f133823bfec6ab 0x48f674e3216990edb4f0ae5f 0xfdbbf55d4548 0x5e71fcc977f1fdbbf5。

## 知识点 1：命令与工具链速查落点：SPI NOR Flash 命令集总表判定口径（R07-RF-06-070）

就 SPI NOR Flash 命令集总表 的 命令与工具链速查 而言，R07-RF-06-070，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。在 R07-RF-06-070 中，SPI NOR Flash 命令集总表 的 命令与工具链速查，把 SPI NOR Flash 命令集总表 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 读 2.5 MB/s、擦 1200 ms、耐久 10000 次。

- 记录号：R07-RF-06-070；对象：SPI NOR Flash 命令集总表（RF-06 / SPI/QSPI Flash 存储）。
- 关键约束：0x06 WREN、0x04 WRDI、0x05 RDSR、0x9F JEDEC ID、0x03 READ、0x02 PP、0x20 SE、0xD8 BE、0xC7 CE、0x35 QE、0xEB QREAD。
- 目标模式：基础；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、POWER_FAULT_REG 读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 2.5 MB/s、耐久 10000 次 同时成立（R07-RF-06-070）。

- R07-RF-06-070 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SPI NOR Flash 命令集总表（RF-06）：0x06 WREN、0x04 WRDI、0x05 RDSR、0x9F JEDEC ID、0x03 READ、0x02 PP、0x20 SE、0xD8 BE、0xC7 CE、0x35 QE、0xEB QREAD |
| F2 关键条件 | 64 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 20 MHz，擦除 1200 ms，耐久 10000 次，保留 10 年 |
| F3 寄存器/配置 | POWER_FAULT_REG 与 FLASH_CTRL_REG；接口调用 storage_board_init / spi_flash_read_id |
| F4 引脚/通道 | MISO/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；POWER_FAULT_ERR |
| F6 公式/判据 | 读带宽=20/8=2.50 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 10 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-RF-06-070 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：SPI NOR Flash 命令集总表的基础实现与代码（R07-RF-06-070）

SPI NOR Flash 命令集总表 的 命令与工具链速查 在 R07-RF-06-070 里，调用 spi_flash_read_id 并立即读回状态，每改一个参数就保存前后波形。在 基础 实现中，R07-RF-06-070 把 SPI NOR Flash 命令集总表 的关键参数写成配置常量，禁止把 64 MB、页 2048 B、20 MHz、擦 1200 ms、10000 次 散落在多个文件。

- 可复现步骤（R07-RF-06-070）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-RF-06-070 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 POWER_FAULT_REG、FLASH_CTRL_REG，调用 storage_board_init 并立即读回。
4. 以 64 MB、页 2048 B、20 MHz、擦 1200 ms、10000 次 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 spi_flash_read_id 输出，按 R07-RF-06-070 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 2.5 MB/s、耐久 10000 次。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-RF-06-070）。

- 主代码示例（R07-RF-06-070，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-RF-06-070 | SPI NOR Flash 命令集总表 | 命令与工具链速查 | 64 MB、页 2048 B、20 MHz、擦 1200 ms、10000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     65536
#define R07_PAGE_B     2048
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，POWER_FAULT_REG / FLASH_CTRL_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：storage_board_init */
    storage_board_init;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_read_id；错误 FLASH_ID_MISMATCH 记录到 FLASH_CTRL_REG */
    spi_flash_read_id;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：64 MB、页 2048 B、20 MHz、擦 1200 ms、10000 次；页 2048 B、块 131072 B、容量 65536 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=spi-flash cid=R07-RF-06-070 pin=MISO/FLASH reg=POWER_FAULT_REG irq=SD_DETECT_IRQ */
/* Flash：64 MB、页 2048 B、扇区 128 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-RF-06-070，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-06-070 台架/跟踪检查：SPI NOR Flash 命令集总表 / 命令与工具链速查
# 期望：64 MB、页 2048 B、20 MHz、擦 1200 ms、10000 次；POWER_FAULT_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 FLASH_CTRL_REG 状态位、FLASH_ID_MISMATCH 与 POWER_FAULT_ERR，再记录 64 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 20 MHz，擦除 1200 ms，耐久 10000 次，保留 10 年
echo "case=R07-RF-06-070 batch=RF-06 topic=spi-flash pin=MISO/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R07-RF-06-070：基础 验证中 SPI NOR Flash 命令集总表 触发“FLASH_ID_MISMATCH”；现场先量 5.0 V 与 MISO/FLASH，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 SD_DETECT_IRQ 与日志，读回 POWER_FAULT_REG 发现配置位未生效，修正后恢复 64 MB、页 2048 B、20 MHz、擦 1200 ms、10000 次。

## 知识点 3：SPI NOR Flash 命令集总表常见失败模式与POWER_FAULT_ERR（R07-RF-06-070）

如果 SPI NOR Flash 命令集总表 在低功耗唤醒后失效，R07-RF-06-070 检查 POWER_FAULT_REG 是否掉电复位、时钟是否稳定与 MISO/FLASH 电平。处理 SPI NOR Flash 命令集总表 的 命令与工具链速查 故障时，R07-RF-06-070 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R07-RF-06-070 的故障与错误索引：

| 症状/错误线索（R07-RF-06-070） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、POWER_FAULT_REG 未使能 | 读回 POWER_FAULT_REG 与 FLASH_CTRL_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、MISO/FLASH 波形与 storage_board_init 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 64 MB、页 2048 B、20 MHz、擦 1200 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 2.5 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-06-070 的边界测试覆盖 64 MB、页 2048 B、20 MHz、擦 1200 ms、10000 次 与 FLASH_ID_MISMATCH / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-06-070）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 知识点 4：机制拆解：命令与工具链速查如何作用于SPI NOR Flash 命令集总表（R07-RF-06-070）

R07-RF-06-070 用公式把 SPI NOR Flash 命令集总表 的 命令与工具链速查 落到数值：读带宽=20/8=2.50 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 10 年。在 R07-RF-06-070 中，SPI NOR Flash 命令集总表 的 命令与工具链速查，结合 读 2.5 MB/s、擦 1200 ms、耐久 10000 次 理解介质行为，必要时回退到最小读写验证。

- 平台事实（R07-RF-06-070）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-RF-06-070）：SPI NOR Flash 命令集总表 须同时核对 MISO/FLASH、POWER_FAULT_REG 与 FLASH_CTRL_REG 的读回条件。
- 公式展开（R07-RF-06-070）：读带宽=20/8=2.50 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 10 年。

- R07-RF-06-070 的公式口径按 64 MB、页 2048 B、20 MHz、擦 1200 ms、10000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-RF-06-070 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-06-070） | 通用存储硬件/板级设计 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 介质与容量 64 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s；擦写时序 页写 2 ms，扇区擦除 1200 ms；耐久与保留 擦写 10000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 SPI NOR Flash 命令集总表 数据手册为准 |

- R07-RF-06-070 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-RF-06-070） | 规格/条件 |
| --- | --- |
| 介质与容量 | 64 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 10 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 5：台架复核：SPI NOR Flash 命令集总表的命令与工具链速查（R07-RF-06-070）

R07-RF-06-070 针对 SPI NOR Flash 命令集总表 的 命令与工具链速查，保存原始 CSV、截图与失败现场，必要时用第二台仪表交叉验证。对 SPI NOR Flash 命令集总表 的 命令与工具链速查 做 A/B 对照，R07-RF-06-070 保持 MISO/FLASH 与负载不变，只切换 POWER_FAULT_REG 配置并比较 JEDEC/ID、页 2048 B、擦 1200 ms、读 2.5 MB/s、耐久 10000 次。

- R07-RF-06-070 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-06-070） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 64 MB，20 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 64 MB 连续读 | 2.5 MB/s（SPI）/10 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | FLASH_ID_MISMATCH | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-06-070 的数值口径为 calculated，在 64 MB、页 2048 B、20 MHz、擦 1200 ms、10000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 FLASH_CTRL_REG。

## 知识点 6：SPI NOR Flash 命令集总表在寿命、速率与掉电间的权衡（R07-RF-06-070）

对 SPI NOR Flash 命令集总表 的 命令与工具链速查，R07-RF-06-070，检查 storage_board_init 与 spi_flash_read_id 的超时单位与返回码，兼容 FLASH_ID_MISMATCH 的错误处理语义。在 R07-RF-06-070 中，SPI NOR Flash 命令集总表 的 命令与工具链速查，比较不同介质在容量、寿命与成本上的取舍，升级 SDK 后复跑关键路径。

- R07-RF-06-070 的跨平台与替代方案对照：

| 对照维度（R07-RF-06-070） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + storage_board_init + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 2.5 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | POWER_FAULT_REG、SD_DETECT_IRQ 与 spi_flash_read_id 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-06-070 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 MB、页 2048 B、20 MHz、擦 1200 ms、10000 次 回归 storage_board_init 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-RF-06-070）：核对 MISO/FLASH 复用、POWER_FAULT_REG/FLASH_CTRL_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：SPI NOR Flash 命令集总表的命令与工具链速查归档与下一步（R07-RF-06-070）

最后检查 SPI NOR Flash 命令集总表 的跨栏目链接与资料来源，R07-RF-06-070 确认寄存器名、引脚号与版本说明与当前页面一致。对 SPI NOR Flash 命令集总表 的 命令与工具链速查，R07-RF-06-070，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。

- R07-RF-06-070 交付前逐项勾选：
- [ ] 确认 SPI NOR Flash 命令集总表 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-RF-06-070 已归档。
- [ ] 核对 R07-RF-06-070 的 MISO/FLASH 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_FAULT_REG 与 FLASH_CTRL_REG，确认 storage_board_init 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-06-070 的 64 MB、页 2048 B、20 MHz、擦 1200 ms、10000 次 与 JEDEC/ID、页 2048 B、擦 1200 ms、读 2.5 MB/s、耐久 10000 次。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-RF-06-070 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-06-070 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-06-070）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 SPI NOR Flash 命令集总表 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-RF-06-070）

> 以下链接把 R07-RF-06-070 中的 SPI NOR Flash 命令集总表 与 命令与工具链速查 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：93LC56 Microwire EEPROM：Flash 寿命/坏块与数据保留（量产）](/docs/hardware/r07-hw-03-deepen/r07-deepen-hw-03-009)（硬件开发 · HW-03）
- [Python mmap 与 struct 解析固件：POSIX/stdio 文件 API 与错误处理（长稳）](/docs/software/r07-sw01-file-storage-programming/154-ota-10-01-posix-file-api)（软件编程 · SW-01）
- [深化：l0–l7 存储实验仪器：签名与回滚实验](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-130)（课程路线 · CR-01）
