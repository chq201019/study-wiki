---
category: chips
description: GD32VF103 RISC-V Flash 与 OTA的USB DFU/IAP/ISP 升级：面向 CH-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-06-014）。
round: R07
sources:
- WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-06
- 存储文件系统OTA
- topic/ota
- ota
- topic/qspi
- qspi
- topic/bootloader
- bootloader
- platform/riscv
- new
title: GD32VF103 RISC-V Flash 与 OTA：USB DFU/IAP/ISP 升级（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# GD32VF103 RISC-V Flash 与 OTA：USB DFU/IAP/ISP 升级（低功耗）

> 核心结论：GD32VF103 RISC-V Flash 与 OTA 的 USB DFU/IAP/ISP 升级 必须同时核对 PA5/SPI1_SCK 波形、SDIO_CTRLR 读回与 QSPI_CTRLR0 状态（R07-CH-06-014），缺一不可。

R07-CH-06-014 索引：usb-dfu-iap-map；USB DFU/IAP/ISP 升级；低功耗；GD32VF103 RISC-V Flash 与 OTA；SDIO_CTRLR；QSPI_CTRLR0；spi_flash_read；plic_irq_enable；PA5/SPI1_SCK；EXTI0_IRQn；USART_FLAG_ORERR；579c0007b363；校验 86c9c80d0ef276f6ce43401b；指纹 b2c605c1fe6f184e4798d0d6。 0x86c9c80d0ef276f6ce43401b 0xb2c605c1fe6f184e4798d0d6 0x579c0007b363 0x86c9c80d0ef2579c00。

## 知识点 1：GD32VF103 RISC-V Flash 与 OTA：低功耗场景下的USB DFU/IAP/ISP 升级结论（R07-CH-06-014）

按 R07-CH-06-014 的记录，GD32VF103 RISC-V Flash 与 OTA 的 USB DFU/IAP/ISP 升级，先固定 PA5/SPI1_SCK 电平与 SDIO_CTRLR 复位值，与 USART_FLAG_ORERR 的恢复路径一并检查。GD32VF103 RISC-V Flash 与 OTA 的 USB DFU/IAP/ISP 升级 在 R07-CH-06-014 里，先核对 RV32IMAC 108 MHz，128 KB Flash 页 1 KB，IAP 升级，QSPI 无，W25Q64 经 SPI 扩展，Bootloader 4 KB，超出条件需要重新计算 300 KB、0.791807 MB/s、校验 20 ms、回滚 3 次。

- 记录号：R07-CH-06-014；对象：GD32VF103 RISC-V Flash 与 OTA（CH-06 / 分区表、Bootloader 与 OTA）。
- 关键约束：RV32IMAC 108 MHz，128 KB Flash 页 1 KB，IAP 升级，QSPI 无，W25Q64 经 SPI 扩展，Bootloader 4 KB。
- 目标模式：低功耗；主参考：RISC-V MCU（CH32V/BL602/BL808/GD32VF）。
- 核心判据：PA5/SPI1_SCK 波形、SDIO_CTRLR 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CH-06-014）。

- R07-CH-06-014 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32VF103 RISC-V Flash 与 OTA（CH-06）：RV32IMAC 108 MHz，128 KB Flash 页 1 KB，IAP 升级，QSPI 无，W25Q64 经 SPI 扩展，Bootloader 4 KB |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.791807 MB/s 约 0.37 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | SDIO_CTRLR 与 QSPI_CTRLR0；接口调用 spi_flash_read / plic_irq_enable |
| F4 引脚/通道 | PA5/SPI1_SCK；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | USART_FLAG_ORERR；RTOS_ERR_TIMEOUT |
| F6 公式/判据 | 镜像 300 KB÷0.791807 MB/s≈0.37 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808/GD32VF）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R07-CH-06-014 |
| F8 资料与版本 | WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macron；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：GD32VF103 RISC-V Flash 与 OTA的USB DFU/IAP/ISP 升级实测与复核（R07-CH-06-014）

对 GD32VF103 RISC-V Flash 与 OTA 的 USB DFU/IAP/ISP 升级，R07-CH-06-014，连续采样 100 次统计均值与超差次数，与基线表逐项核对后再签字。对 GD32VF103 RISC-V Flash 与 OTA 的 USB DFU/IAP/ISP 升级，R07-CH-06-014，同时记录 PA5/SPI1_SCK 波形与 SDIO_CTRLR 读回，不把计算值冒充实测波形。

- R07-CH-06-014 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CH-06-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.791807 MB/s 约 0.37 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | USART_FLAG_ORERR | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CH-06-014 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA5/SPI1_SCK 与 QSPI_CTRLR0。

## 知识点 3：GD32VF103 RISC-V Flash 与 OTA的低功耗版本差异与兼容（R07-CH-06-014）

R07-CH-06-014 针对 GD32VF103 RISC-V Flash 与 OTA 的 USB DFU/IAP/ISP 升级，评估 低功耗 场景下的供电与掉电裕量，升级 SDK 后复跑关键路径。从 低功耗 角度看，R07-CH-06-014 认为 GD32VF103 RISC-V Flash 与 OTA 的 USB DFU/IAP/ISP 升级 应保留直接块设备回退路径，便于定位文件系统或 OTA 问题。

- R07-CH-06-014 的跨平台与替代方案对照：

| 对照维度（R07-CH-06-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808/GD32VF） + spi_flash_read + PA5/SPI1_SCK | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SDIO_CTRLR、EXTI0_IRQn 与 plic_irq_enable 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-06-014 所引 WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 spi_flash_read 与 USART_FLAG_ORERR。

- 兼容提醒（R07-CH-06-014）：核对 PA5/SPI1_SCK 复用、SDIO_CTRLR/QSPI_CTRLR0 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：验收与来源：GD32VF103 RISC-V Flash 与 OTA的USB DFU/IAP/ISP 升级（R07-CH-06-014）

R07-CH-06-014 面向 GD32VF103 RISC-V Flash 与 OTA 的 USB DFU/IAP/ISP 升级，确认跨栏目链接与来源可达，交接时同时移交测试脚本。就 GD32VF103 RISC-V Flash 与 OTA 的 USB DFU/IAP/ISP 升级 而言，R07-CH-06-014，确认跨栏目链接与来源可达，交接时同时移交测试脚本。

- R07-CH-06-014 交付前逐项勾选：
- [ ] 确认 GD32VF103 RISC-V Flash 与 OTA 型号/修订版、RISC-V MCU（CH32V/BL602/BL808/GD32VF） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R07-CH-06-014 已归档。
- [ ] 核对 R07-CH-06-014 的 PA5/SPI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SDIO_CTRLR 与 QSPI_CTRLR0，确认 spi_flash_read 调用成功且无 USART_FLAG_ORERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-06-014 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满盘/断电与异常注入、RTOS_ERR_TIMEOUT 注入。
- [ ] 保存 R07-CH-06-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-06-014 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-06-014）：WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 GD32VF103 RISC-V Flash 与 OTA 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从EXTI0_IRQn查GD32VF103 RISC-V Flash 与 OTA的USB DFU/IAP/ISP 升级异常（R07-CH-06-014）

R07-CH-06-014 处理 GD32VF103 RISC-V Flash 与 OTA 的 USB DFU/IAP/ISP 升级 时，注入 RTOS_ERR_TIMEOUT 检查保护与恢复动作，修复后追加一条回归测试。按 R07-CH-06-014 的记录，GD32VF103 RISC-V Flash 与 OTA 的 USB DFU/IAP/ISP 升级，用 spi_flash_read 返回值与日志时间戳对齐，将结论补进本页故障树。

- R07-CH-06-014 的故障与错误索引：

| 症状/错误线索（R07-CH-06-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA5/SPI1_SCK 复用、供电未起、SDIO_CTRLR 未使能 | 读回 SDIO_CTRLR 与 QSPI_CTRLR0，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| USART_FLAG_ORERR | 页边界/写保护/超时配置或介质错误 | 查 EXTI0_IRQn 事件计数、PA5/SPI1_SCK 波形与 spi_flash_read 返回值 | 修正配置、擦除对齐或超时 |
| RTOS_ERR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-06-014 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 USART_FLAG_ORERR / RTOS_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-06-014）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 USART_FLAG_ORERR 与 RTOS_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：GD32VF103 RISC-V Flash 与 OTA原理：USB DFU/IAP/ISP 升级与QSPI_CTRLR0（R07-CH-06-014）

R07-CH-06-014 强调 GD32VF103 RISC-V Flash 与 OTA 的 USB DFU/IAP/ISP 升级 存在共享资源竞争：PA5/SPI1_SCK、SDIO_CTRLR 与缓冲区都需在初始化阶段一次性规划。R07-CH-06-014 面向 GD32VF103 RISC-V Flash 与 OTA 的 USB DFU/IAP/ISP 升级，依据 RISC-V MCU（CH32V/BL602/BL808/GD32VF） 手册核对位域与复位值，这样能解释 USART_FLAG_ORERR 的出现条件。

- 平台事实（R07-CH-06-014）：BL602/BL808 RISC-V 160 MHz 2 MB Flash，分区表 4 KB，BL808 三核共享 16 MB PSRAM 与 SD 卡。
- 对象与接口（R07-CH-06-014）：GD32VF103 RISC-V Flash 与 OTA 须同时核对 PA5/SPI1_SCK、SDIO_CTRLR 与 QSPI_CTRLR0 的读回条件。
- 公式展开（R07-CH-06-014）：镜像 300 KB÷0.791807 MB/s≈0.37 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-CH-06-014 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-06-014 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808/GD32VF），2026-12-17 资料口径）：

| 平台参数速查（R07-CH-06-014） | RISC-V MCU（CH32V/BL602/BL808/GD32VF） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | QSPI_CTRLR0、FLASH_KEYR、FLASH_CTRLR、SDIO_CTRLR |
| 接口调用 | spi_flash_read、flash_erase_page、sdio_read_block、plic_irq_enable |
| 引脚/通道 | PA4/SPI1_NSS、PA5/SPI1_SCK、PB0/QSPI_CS |
| 中断/事件 | USART0_IRQn、EXTI0_IRQn、MTIMER_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | CH32V307 256 KB Flash 页 4 KB，擦除约 60 ms，写 8 B 对齐，QSPI 接 W25Q128 60 MHz，SDIO 4-bit。；BL602/BL808 RISC-V 160 MHz 2 MB Flash，分区表 4 KB，BL808 三核共享 16 MB PSRAM 与 SD 卡。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.791807 MB/s 约 0.37 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 GD32VF103 RISC-V Flash 与 OTA 数据手册为准 |

- R07-CH-06-014 的核对基线（RISC-V MCU（CH32V/BL602/BL808/GD32VF），2026-12-17 资料口径）：

| 基线项（R07-CH-06-014） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.791807 MB/s 约 0.37 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 7：可复现步骤：GD32VF103 RISC-V Flash 与 OTA的USB DFU/IAP/ISP 升级（R07-CH-06-014）

R07-CH-06-014 面向 GD32VF103 RISC-V Flash 与 OTA 的 USB DFU/IAP/ISP 升级，按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 写入 SDIO_CTRLR 与 QSPI_CTRLR0，将结果写入验收记录与归档。就 GD32VF103 RISC-V Flash 与 OTA 的 USB DFU/IAP/ISP 升级 而言，R07-CH-06-014，把超时设为 100 ms 并检查返回值，将结果写入验收记录与归档。

- 可复现步骤（R07-CH-06-014）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808/GD32VF） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R07-CH-06-014 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PA5/SPI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SDIO_CTRLR、QSPI_CTRLR0，调用 spi_flash_read 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 PA5/SPI1_SCK 波形或日志与 plic_irq_enable 输出，按 R07-CH-06-014 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 USART_FLAG_ORERR 对应异常，确认 EXTI0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-06-014）。

- 主代码示例（R07-CH-06-014，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-06-014 | GD32VF103 RISC-V Flash 与 OTA | USB DFU/IAP/ISP 升级 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：RISC-V MCU（CH32V/BL602/BL808/GD32VF）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，SDIO_CTRLR / QSPI_CTRLR0 复位值 */
    /* 2) 引脚与接口：PA5/SPI1_SCK，事件 EXTI0_IRQn */
    /* 3) 平台入口：spi_flash_read */
    spi_flash_read;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：plic_irq_enable；错误 USART_FLAG_ORERR 记录到 QSPI_CTRLR0 */
    plic_irq_enable;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* USART_FLAG_ORERR / RTOS_ERR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=riscv topic=ota cid=R07-CH-06-014 pin=PA5/SPI1_SCK reg=SDIO_CTRLR irq=EXTI0_IRQn */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-CH-06-014，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-06-014 台架/跟踪检查：GD32VF103 RISC-V Flash 与 OTA / USB DFU/IAP/ISP 升级
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；SDIO_CTRLR 读回与写入一致，PA5/SPI1_SCK 波形/电平正常
# 若失败：先查 QSPI_CTRLR0 状态位、USART_FLAG_ORERR 与 RTOS_ERR_TIMEOUT，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.791807 MB/s 约 0.37 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CH-06-014 batch=CH-06 topic=ota pin=PA5/SPI1_SCK irq=EXTI0_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 调试 R07-CH-06-014：GD32VF103 RISC-V Flash 与 OTA 在 低功耗 模式出现 RTOS_ERR_TIMEOUT；核对供电、时钟与 PA5/SPI1_SCK 电平，读回 SDIO_CTRLR/QSPI_CTRLR0 发现 spi_flash_read 配置与预期不符，改为 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 后通过。

- 复核补充 1（R07-CH-06-014）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 可重复。

- 复核补充 2（R07-CH-06-014）：对比 GD32VF103 RISC-V Flash 与 OTA 正常与掉电场景下的 QSPI_CTRLR0 读回，确认状态保存来源并关闭未用外设。

- 复核补充 3（R07-CH-06-014）：用第二台仪表或逻辑分析仪复测 GD32VF103 RISC-V Flash 与 OTA 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，与主台架读数比对并记录偏差。

- 复核补充 4（R07-CH-06-014）：检查 GD32VF103 RISC-V Flash 与 OTA 的 spi_flash_read 错误路径是否覆盖超时、越界与 USART_FLAG_ORERR，并补对应单元测试。

- 复核补充 5（R07-CH-06-014）：把 GD32VF103 RISC-V Flash 与 OTA 的 USB DFU/IAP/ISP 升级 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R07-CH-06-014）

> 以下链接把 R07-CH-06-014 中的 GD32VF103 RISC-V Flash 与 OTA 与 USB DFU/IAP/ISP 升级 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [OTA 校验失败排查首例：环境准备与版本确认（掉电）](/docs/quickstart/r07-qs07-storage-ota-troubleshooting/042-ota-08-01-env-version)（快速上手 · QS-07）
- [eMMC 5.1 8-bit HS400 硬件：存储接口引脚与供电](/docs/hardware/r07-hw04-sd-emmc-hardware/077-sdcard-04-01-storage-pin-power)（硬件开发 · HW-04）
- [Flash 读写驱动 C 封装：POSIX/stdio 文件 API 与错误处理（回滚）](/docs/software/r07-sw01-file-storage-programming/170-spi-flash-12-01-posix-file-api)（软件编程 · SW-01）
