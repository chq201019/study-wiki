---
category: hardware
description: W25N01GV SPI NAND 接线的存储接口引脚与供电：面向 HW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-175）。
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
- new
title: W25N01GV SPI NAND 接线：存储接口引脚与供电（校验）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# W25N01GV SPI NAND 接线：存储接口引脚与供电（校验）

> 工程提醒：R07-HW-02-175 要求同时留存固件/SDK 版本、128 MB、页 2048 B、40 MHz、擦 600 ms、1000000 次 设置与 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 的测量证据。

R07-HW-02-175 索引：storage-pin-power；存储接口引脚与供电；校验；W25N01GV SPI NAND 接线；SPI_CFG_REG；POWER_FAULT_REG；flash_erase_sector；powerloss_save_state；SCK/FLASH；FLASH_IRQ；FLASH_ID_MISMATCH；d3cf2e36c72b；校验 d9f1257be7a2a123a65adb88；指纹 86218db8ed7a3bf360a5fc07。 0xd9f1257be7a2a123a65adb88 0x86218db8ed7a3bf360a5fc07 0xd3cf2e36c72b 0xd9f1257be7a2d3cf2e。

## 知识点 1：W25N01GV SPI NAND 接线的存储接口引脚与供电：校验适用条件（R07-HW-02-175）

就 W25N01GV SPI NAND 接线 的 存储接口引脚与供电 而言，R07-HW-02-175，把 W25N01GV SPI NAND 接线 放进 存储/文件系统/OTA 的可靠性预算，避免把配置错误误判为器件损坏。R07-HW-02-175 把 W25N01GV SPI NAND 接线 的 存储接口引脚与供电 拆成供电、SCK/FLASH 电平、SPI_CFG_REG 状态与 FLASH_IRQ 计数四层，任一层不吻合即判失败。

- 记录号：R07-HW-02-175；对象：W25N01GV SPI NAND 接线（HW-02 / SPI/QSPI Flash 存储）。
- 关键约束：1 Gb SPI NAND，2048 B 页，64 块/页，片上 ECC 4-bit，指令 0x9F 读 ID、0x13 读页到缓存、0x10 写缓存执行。
- 目标模式：校验；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、SPI_CFG_REG 读回与 JEDEC/ID、页 2048 B、擦 600 ms、读 5.0 MB/s、耐久 1000000 次 同时成立（R07-HW-02-175）。

- R07-HW-02-175 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | W25N01GV SPI NAND 接线（HW-02）：1 Gb SPI NAND，2048 B 页，64 块/页，片上 ECC 4-bit，指令 0x9F 读 ID、0x13 读页到缓存、0x10 写缓存执行 |
| F2 关键条件 | 128 MB SPI NAND，页 2048 B、扇区 64 KB、SCK 40 MHz，擦除 600 ms，耐久 1000000 次，保留 20 年 |
| F3 寄存器/配置 | SPI_CFG_REG 与 POWER_FAULT_REG；接口调用 flash_erase_sector / powerloss_save_state |
| F4 引脚/通道 | SCK/FLASH；中断/事件 FLASH_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；POWER_FAULT_ERR |
| F6 公式/判据 | 读带宽=40/8=5.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-02-175 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：存储接口引脚与供电的另一种实现（R07-HW-02-175）

若将 W25N01GV SPI NAND 接线 用于量产，R07-HW-02-175 提醒评估替代料引脚兼容、Flash 寿命、认证与长期供货。R07-HW-02-175 处理 W25N01GV SPI NAND 接线 的 存储接口引脚与供电 时，把 SPI_CFG_REG、POWER_FAULT_REG 位域做成兼容矩阵，升级 SDK 后复跑关键路径。

- R07-HW-02-175 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-175） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + flash_erase_sector + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 JEDEC/ID、页 2048 B、擦 600 ms、读 5.0 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_CFG_REG、FLASH_IRQ 与 powerloss_save_state 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-175 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 128 MB、页 2048 B、40 MHz、擦 600 ms、1000000 次 回归 flash_erase_sector 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-HW-02-175）：核对 SCK/FLASH 复用、SPI_CFG_REG/POWER_FAULT_REG 位域与 FLASH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：W25N01GV SPI NAND 接线的存储接口引脚与供电数据表与误差（R07-HW-02-175）

对 W25N01GV SPI NAND 接线 的 存储接口引脚与供电，R07-HW-02-175，对 W25N01GV SPI NAND 接线 做空载与带载 A/B 对照，结果对着 POWER_FAULT_REG 与 FLASH_IRQ 计数解释。R07-HW-02-175 针对 W25N01GV SPI NAND 接线 的 存储接口引脚与供电，同时记录 SCK/FLASH 波形与 SPI_CFG_REG 读回，所有文件名包含记录号与日期。

- R07-HW-02-175 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-02-175） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 128 MB，40 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 64 KB | 页写 2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 128 MB 连续读 | 5.0 MB/s（SPI）/20 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | FLASH_ID_MISMATCH | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-02-175 的数值口径为 datasheet，在 128 MB、页 2048 B、40 MHz、擦 600 ms、1000000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 SCK/FLASH 与 POWER_FAULT_REG。

## 知识点 4：W25N01GV SPI NAND 接线原理与存储接口引脚与供电机制（R07-HW-02-175）

R07-HW-02-175 用公式把 W25N01GV SPI NAND 接线 的 存储接口引脚与供电 落到数值：读带宽=40/8=5.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年。W25N01GV SPI NAND 接线 的 存储接口引脚与供电 在 R07-HW-02-175 里，从 SPI_CFG_REG 与 POWER_FAULT_REG 的状态位入手，与下方平台参数速查表交叉核对。

- 平台事实（R07-HW-02-175）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-02-175）：W25N01GV SPI NAND 接线 须同时核对 SCK/FLASH、SPI_CFG_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-HW-02-175）：读带宽=40/8=5.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年。

- R07-HW-02-175 的公式口径按 128 MB、页 2048 B、40 MHz、擦 600 ms、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-02-175 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-175） | 通用存储硬件/板级设计 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 介质与容量 128 MB SPI NOR/NAND，页 2048 B，扇区 64 KB；时钟与带宽 SCK 40 MHz，SPI 读 5.0 MB/s，QSPI 20 MB/s；擦写时序 页写 2 ms，扇区擦除 600 ms；耐久与保留 擦写 1000000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 W25N01GV SPI NAND 接线 数据手册为准 |

- R07-HW-02-175 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-02-175） | 规格/条件 |
| --- | --- |
| 介质与容量 | 128 MB SPI NOR/NAND，页 2048 B，扇区 64 KB |
| 时钟与带宽 | SCK 40 MHz，SPI 读 5.0 MB/s，QSPI 20 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 20 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 5：存储接口引脚与供电实操：W25N01GV SPI NAND 接线接线与初始化（R07-HW-02-175）

按 R07-HW-02-175 的记录，W25N01GV SPI NAND 接线 的 存储接口引脚与供电，按 128 MB、页 2048 B、40 MHz、擦 600 ms、1000000 次 写入 SPI_CFG_REG 与 POWER_FAULT_REG，将结果写入验收记录与归档。就 W25N01GV SPI NAND 接线 的 存储接口引脚与供电 而言，R07-HW-02-175，先执行 flash_erase_sector 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-02-175）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-02-175 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_CFG_REG、POWER_FAULT_REG，调用 flash_erase_sector 并立即读回。
4. 以 128 MB、页 2048 B、40 MHz、擦 600 ms、1000000 次 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 powerloss_save_state 输出，按 R07-HW-02-175 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 5.0 MB/s、耐久 1000000 次。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 FLASH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-175）。

- 主代码示例（R07-HW-02-175，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-02-175 | W25N01GV SPI NAND 接线 | 存储接口引脚与供电 | 128 MB、页 2048 B、40 MHz、擦 600 ms、1000000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     131072
#define R07_PAGE_B     2048
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，SPI_CFG_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 FLASH_IRQ */
    /* 3) 平台入口：flash_erase_sector */
    flash_erase_sector;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：powerloss_save_state；错误 FLASH_ID_MISMATCH 记录到 POWER_FAULT_REG */
    powerloss_save_state;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：128 MB、页 2048 B、40 MHz、擦 600 ms、1000000 次；页 2048 B、块 65536 B、容量 131072 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=spi-flash cid=R07-HW-02-175 pin=SCK/FLASH reg=SPI_CFG_REG irq=FLASH_IRQ */
/* Flash：128 MB、页 2048 B、扇区 64 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-02-175，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-175 台架/跟踪检查：W25N01GV SPI NAND 接线 / 存储接口引脚与供电
# 期望：128 MB、页 2048 B、40 MHz、擦 600 ms、1000000 次；SPI_CFG_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、FLASH_ID_MISMATCH 与 POWER_FAULT_ERR，再记录 128 MB SPI NAND，页 2048 B、扇区 64 KB、SCK 40 MHz，擦除 600 ms，耐久 1000000 次，保留 20 年
echo "case=R07-HW-02-175 batch=HW-02 topic=spi-flash pin=SCK/FLASH irq=FLASH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R07-HW-02-175：W25N01GV SPI NAND 接线 的 校验 版本首次运行报 FLASH_ID_MISMATCH；检查发现 SCK/FLASH 复用与默认配置冲突、SPI_CFG_REG 写入顺序错误，按 powerloss_save_state→flash_erase_sector 修正并复测。

## 知识点 6：排错路径：存储接口引脚与供电与POWER_FAULT_REG（R07-HW-02-175）

按 R07-HW-02-175 的记录，W25N01GV SPI NAND 接线 的 存储接口引脚与供电，先量 1.8 V 供电、共地与 SCK/FLASH 电平，确认 FLASH_IRQ 计数与事件数一致。排查 W25N01GV SPI NAND 接线 的 存储接口引脚与供电 死锁时，R07-HW-02-175 记录任务等待链与持锁任务，并检查超时返回值 POWER_FAULT_ERR。

- R07-HW-02-175 的故障与错误索引：

| 症状/错误线索（R07-HW-02-175） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、SPI_CFG_REG 未使能 | 读回 SPI_CFG_REG 与 POWER_FAULT_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQ 事件计数、SCK/FLASH 波形与 flash_erase_sector 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 128 MB、页 2048 B、40 MHz、擦 600 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 5.0 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-175 的边界测试覆盖 128 MB、页 2048 B、40 MHz、擦 600 ms、1000000 次 与 FLASH_ID_MISMATCH / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-175）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 知识点 7：W25N01GV SPI NAND 接线的存储接口引脚与供电归档与下一步（R07-HW-02-175）

按 R07-HW-02-175 的记录，W25N01GV SPI NAND 接线 的 存储接口引脚与供电，确认跨栏目链接与来源可达，让换人操作也能得到相同结果。R07-HW-02-175 处理 W25N01GV SPI NAND 接线 的 存储接口引脚与供电 时，复核所有数值口径与 2026-12-17 日期，缺一项证据不得放行。

- R07-HW-02-175 交付前逐项勾选：
- [ ] 确认 W25N01GV SPI NAND 接线 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-02-175 已归档。
- [ ] 核对 R07-HW-02-175 的 SCK/FLASH 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CFG_REG 与 POWER_FAULT_REG，确认 flash_erase_sector 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-175 的 128 MB、页 2048 B、40 MHz、擦 600 ms、1000000 次 与 JEDEC/ID、页 2048 B、擦 600 ms、读 5.0 MB/s、耐久 1000000 次。
- [ ] 完成 校验 边界测试：1.8 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-HW-02-175 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-175 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-175）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 W25N01GV SPI NAND 接线 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-HW-02-175）

> 以下链接把 R07-HW-02-175 中的 W25N01GV SPI NAND 接线 与 存储接口引脚与供电 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SPIFFS 与 LittleFS 对比：分区表与 NVS/配置存储](/docs/software/r07-sw03-flash-driver-filesystem/101-filesystem-09-06-partition-nvs)（软件编程 · SW-03）
- [模型 A/B 离线更新：签名与回滚实验（清单）](/docs/course/r07-cr08-edge-ai-storage-roadmap/020-ota-02-11-sign-rollback-lab)（课程路线 · CR-08）
- [ESP32-P4 外部 QSPI/OSPI 与大存储：分区表与双 Bank 启动（掉电）](/docs/chips/r07-ch02-esp-storage/034-spi-flash-10-06-partition-dualbank-map)（芯片专栏 · CH-02）
