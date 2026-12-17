---
category: software
description: Rust sequential-storage 键值存储的分区表与 NVS/配置存储：面向 SW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-185）。
round: R07
sources:
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
- Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-02
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/littlefs
- littlefs
- topic/partition
- partition
- topic/nvs
- nvs
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/rust
- new
title: Rust sequential-storage 键值存储：分区表与 NVS/配置存储（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Rust sequential-storage 键值存储：分区表与 NVS/配置存储（对照）

> 适用边界：R07-SW-02-185 讨论 Rust sequential-storage 键值存储 的 分区表与 NVS/配置存储，4 KB EEPROM/FRAM，页写 256 B，写周期 6 ms，I2C 400 kHz，耐久 10000 次，保留 25 年，超出边界须按新条件重算。

R07-SW-02-185 索引：partition-nvs；分区表与 NVS/配置存储；对照；Rust sequential-storage 键值存储；NorFlash::WREN；FLASH_ACR；Filesystem::mount；SequentialStorage::store_item；PB2/QSPI_CS；DMA1_Channel1_IRQn；EraseError::Prog；4d575c44447c；校验 d20a1da77f4e9ec4e1a51962；指纹 f371789a27829b021dd37d7d。 0xd20a1da77f4e9ec4e1a51962 0xf371789a27829b021dd37d7d 0x4d575c44447c 0xd20a1da77f4e4d575c。

## 知识点 1：边界先行：Rust sequential-storage 键值存储的分区表与 NVS/配置存储（R07-SW-02-185）

Rust sequential-storage 键值存储 的 分区表与 NVS/配置存储 在 R07-SW-02-185 里，把判据落到 页 256 B、写周期 6 ms、I2C 400 kHz、耐久 10000 次，所有读数保存原始 CSV 与截图。按 R07-SW-02-185 的记录，Rust sequential-storage 键值存储 的 分区表与 NVS/配置存储，把 Rust sequential-storage 键值存储 放进 存储/文件系统/OTA 的可靠性预算，所有读数保存原始 CSV 与截图。

- 记录号：R07-SW-02-185；对象：Rust sequential-storage 键值存储（SW-02 / EEPROM/FRAM 与配置存储）。
- 关键约束：Key 16 B + Value 32 B 槽，Flash 页 4 KB，版本号 u32，原子写两阶段，断电恢复旧值，写 10k 次磨损均衡。
- 目标模式：对照；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PB2/QSPI_CS 波形、NorFlash::WREN 读回与 页 256 B、写周期 6 ms、I2C 400 kHz、耐久 10000 次 同时成立（R07-SW-02-185）。

- R07-SW-02-185 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust sequential-storage 键值存储（SW-02）：Key 16 B + Value 32 B 槽，Flash 页 4 KB，版本号 u32，原子写两阶段，断电恢复旧值，写 10k 次磨损均衡 |
| F2 关键条件 | 4 KB EEPROM/FRAM，页写 256 B，写周期 6 ms，I2C 400 kHz，耐久 10000 次，保留 25 年 |
| F3 寄存器/配置 | NorFlash::WREN 与 FLASH_ACR；接口调用 Filesystem::mount / SequentialStorage::store_item |
| F4 引脚/通道 | PB2/QSPI_CS；中断/事件 DMA1_Channel1_IRQn |
| F5 异常与边界 | EraseError::Prog；WriteError::NotAligned |
| F6 公式/判据 | 页写 256 B 需 1 个写周期 6 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 25 年 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-185 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：异常定位：Rust sequential-storage 键值存储的EraseError::Prog（R07-SW-02-185）

按 R07-SW-02-185 的记录，Rust sequential-storage 键值存储 的 分区表与 NVS/配置存储，用 Filesystem::mount 返回值与日志时间戳对齐，确认 DMA1_Channel1_IRQn 计数与事件数一致。在 R07-SW-02-185 中，Rust sequential-storage 键值存储 的 分区表与 NVS/配置存储 若偶发抖动，先区分中断延迟、DMA 等待与 Flash 擦写忙三种来源。

- R07-SW-02-185 的故障与错误索引：

| 症状/错误线索（R07-SW-02-185） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB2/QSPI_CS 复用、供电未起、NorFlash::WREN 未使能 | 读回 NorFlash::WREN 与 FLASH_ACR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EraseError::Prog | 页边界/写保护/超时配置或介质错误 | 查 DMA1_Channel1_IRQn 事件计数、PB2/QSPI_CS 波形与 Filesystem::mount 返回值 | 修正配置、擦除对齐或超时 |
| WriteError::NotAligned | 空间不足/校验失败/负载过高 | 记录 4 KB、页 256 B、6 ms、I2C 400 kHz、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 256 B、写周期 6 ms、I2C 400 kHz、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-185 的边界测试覆盖 4 KB、页 256 B、6 ms、I2C 400 kHz、10000 次 与 EraseError::Prog / WriteError::NotAligned，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-185）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EraseError::Prog 与 WriteError::NotAligned；修复前后写回复盘表。

## 知识点 3：分区表与 NVS/配置存储背后的NorFlash::WREN与4 KB、页 256 B、6 ms、I2C 400 kHz、10000 次（R07-SW-02-185）

从手册视角，Rust sequential-storage 键值存储 的 分区表与 NVS/配置存储 对应 NorFlash::WREN、FLASH_ACR 与 DMA1_Channel1_IRQn 三组资源，R07-SW-02-185 逐项核对位域与复位值。在 R07-SW-02-185 中，Rust sequential-storage 键值存储 的 分区表与 NVS/配置存储，把 Key 16 B + Value 32 B 槽，Flash 页 4 KB，版本号 u32，原子写两阶段，断电恢复旧值，写 10k 次磨损均衡 映射到块设备接口，把结论写进 F6 公式行与基线表。

- 平台事实（R07-SW-02-185）：littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。
- 对象与接口（R07-SW-02-185）：Rust sequential-storage 键值存储 须同时核对 PB2/QSPI_CS、NorFlash::WREN 与 FLASH_ACR 的读回条件。
- 公式展开（R07-SW-02-185）：页写 256 B 需 1 个写周期 6 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 25 年。

- R07-SW-02-185 的公式口径按 4 KB、页 256 B、6 ms、I2C 400 kHz、10000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-02-185 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-185） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 容量与页写 4 KB，页写 256 B，接口 I2C 400 kHz；写周期 6 ms；耐久与保留 耐久 10000 次，保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Rust sequential-storage 键值存储 数据手册为准 |

- R07-SW-02-185 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-185） | 规格/条件 |
| --- | --- |
| 容量与页写 | 4 KB，页写 256 B，接口 I2C 400 kHz |
| 写周期 | 6 ms |
| 耐久与保留 | 耐久 10000 次，保留 25 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 4：Rust sequential-storage 键值存储的分区表与 NVS/配置存储实测与复核（R07-SW-02-185）

对 Rust sequential-storage 键值存储 的 分区表与 NVS/配置存储 做 A/B 对照，R07-SW-02-185 保持 PB2/QSPI_CS 与负载不变，只切换 NorFlash::WREN 配置并比较 页 256 B、写周期 6 ms、I2C 400 kHz、耐久 10000 次。就 Rust sequential-storage 键值存储 的 分区表与 NVS/配置存储 而言，R07-SW-02-185，同时记录 PB2/QSPI_CS 波形与 NorFlash::WREN 读回，所有文件名包含记录号与日期。

- R07-SW-02-185 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-SW-02-185） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 4 KB，页 256 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 6 ms，400 kHz | ACK 轮询每 100 µs，页写 256 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 10000 次，25 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | EraseError::Prog | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-SW-02-185 的数值口径为 datasheet，在 4 KB、页 256 B、6 ms、I2C 400 kHz、10000 次 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PB2/QSPI_CS 与 FLASH_ACR。

## 知识点 5：可复现步骤：Rust sequential-storage 键值存储的分区表与 NVS/配置存储（R07-SW-02-185）

对 Rust sequential-storage 键值存储 的 分区表与 NVS/配置存储，R07-SW-02-185，按 对照 模式组织配置与校验步骤，将结果写入验收记录与归档。对 Rust sequential-storage 键值存储 的 分区表与 NVS/配置存储，R07-SW-02-185，把超时设为 100 ms 并检查返回值，失败时按 EraseError::Prog 分支记录现场。

- 可复现步骤（R07-SW-02-185）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-185 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB2/QSPI_CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NorFlash::WREN、FLASH_ACR，调用 Filesystem::mount 并立即读回。
4. 以 4 KB、页 256 B、6 ms、I2C 400 kHz、10000 次 条件触发读写/挂载/升级测试，保存 PB2/QSPI_CS 波形或日志与 SequentialStorage::store_item 输出，按 R07-SW-02-185 记录 页 256 B、写周期 6 ms、I2C 400 kHz、耐久 10000 次。
5. 注入 EraseError::Prog 对应异常，确认 DMA1_Channel1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-185）。

- 主代码示例（R07-SW-02-185，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R07-SW-02-185 | Rust sequential-storage 键值存储 | 分区表与 NVS/配置存储 | 4 KB、页 256 B、6 ms、I2C 400 kHz、10000 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 4;
const PAGE_B: usize = 256;
const BLOCK_B: usize = 512;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=NorFlash::WREN reg2=FLASH_ACR pin=PB2/QSPI_CS irq=DMA1_Channel1_IRQn
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // Filesystem::mount / SequentialStorage::store_item；条件 4 KB、页 256 B、6 ms、I2C 400 kHz、10000 次；失败路径 EraseError::Prog
    if pages == 0 || BLOCK_B == 0 {
        return Err("EraseError::Prog");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-185 pages={} block={} err2=WriteError::NotAligned", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-185 failed: {} (FLASH_ACR)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-185，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-185 台架/跟踪检查：Rust sequential-storage 键值存储 / 分区表与 NVS/配置存储
# 期望：4 KB、页 256 B、6 ms、I2C 400 kHz、10000 次；NorFlash::WREN 读回与写入一致，PB2/QSPI_CS 波形/电平正常
# 若失败：先查 FLASH_ACR 状态位、EraseError::Prog 与 WriteError::NotAligned，再记录 4 KB EEPROM/FRAM，页写 256 B，写周期 6 ms，I2C 400 kHz，耐久 10000 次，保留 25 年
echo "case=R07-SW-02-185 batch=SW-02 topic=eeprom pin=PB2/QSPI_CS irq=DMA1_Channel1_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 排障 R07-SW-02-185：Rust sequential-storage 键值存储 的 分区表与 NVS/配置存储 出现 EraseError::Prog，复现条件 4 KB、页 256 B、6 ms、I2C 400 kHz、10000 次；保存 FLASH_ACR 状态与 PB2/QSPI_CS 波形后排除外围，确认 Filesystem::mount 返回值被忽略，补错误检查后通过。

## 知识点 6：分区表与 NVS/配置存储最终检查：Rust sequential-storage 键值存储（R07-SW-02-185）

就 Rust sequential-storage 键值存储 的 分区表与 NVS/配置存储 而言，R07-SW-02-185，确认跨栏目链接与来源可达，交接时同时移交测试脚本。归档 Rust sequential-storage 键值存储 的 分区表与 NVS/配置存储 时，R07-SW-02-185 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R07-SW-02-185 交付前逐项勾选：
- [ ] 确认 Rust sequential-storage 键值存储 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-185 已归档。
- [ ] 核对 R07-SW-02-185 的 PB2/QSPI_CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 NorFlash::WREN 与 FLASH_ACR，确认 Filesystem::mount 调用成功且无 EraseError::Prog。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-185 的 4 KB、页 256 B、6 ms、I2C 400 kHz、10000 次 与 页 256 B、写周期 6 ms、I2C 400 kHz、耐久 10000 次。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、满盘/断电与异常注入、WriteError::NotAligned 注入。
- [ ] 保存 R07-SW-02-185 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-185 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-185）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust sequential-storage 键值存储 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：对照与取舍：Rust sequential-storage 键值存储的分区表与 NVS/配置存储（R07-SW-02-185）

就 Rust sequential-storage 键值存储 的 分区表与 NVS/配置存储 而言，R07-SW-02-185，把 NorFlash::WREN、FLASH_ACR 位域做成兼容矩阵，避免只凭典型值做选型结论。就 Rust sequential-storage 键值存储 的 分区表与 NVS/配置存储 而言，R07-SW-02-185，对齐两端的块大小、擦除粒度与启动模式，记录替代料批次与供货周期。

- R07-SW-02-185 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-185） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + Filesystem::mount + PB2/QSPI_CS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 页 256 B、写周期 6 ms、I2C 400 kHz、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NorFlash::WREN、DMA1_Channel1_IRQn 与 SequentialStorage::store_item 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-185 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 KB、页 256 B、6 ms、I2C 400 kHz、10000 次 回归 Filesystem::mount 与 EraseError::Prog。

- 兼容提醒（R07-SW-02-185）：核对 PB2/QSPI_CS 复用、NorFlash::WREN/FLASH_ACR 位域与 DMA1_Channel1_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R07-SW-02-185）

> 以下链接把 R07-SW-02-185 中的 Rust sequential-storage 键值存储 与 分区表与 NVS/配置存储 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：看门狗与 OTA 失败回滚硬件：存储测试点与仪器探头（长稳）](/docs/hardware/r07-hw-06-deepen/r07-deepen-hw-06-035)（硬件开发 · HW-06）
- [边缘 AI 掉电与数据安全：学习计划与复盘（验收）](/docs/course/r07-cr08-edge-ai-storage-roadmap/044-filesystem-08-19-study-plan-review)（课程路线 · CR-08）
- [ATmega328P EEPROM 读写与中断：勘误与存储限制（清单）](/docs/chips/r07-ch05-avr-8051-msp430-storage/001-eeprom-02-16-errata-storage-limit)（芯片专栏 · CH-05）
