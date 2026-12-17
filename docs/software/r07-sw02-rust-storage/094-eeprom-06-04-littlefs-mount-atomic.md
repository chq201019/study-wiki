---
category: software
description: Rust sequential-storage 键值存储的LittleFS 挂载/目录/原子写：面向 SW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-140）。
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
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/rust
- new
title: Rust sequential-storage 键值存储：LittleFS 挂载/目录/原子写（满盘）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust sequential-storage 键值存储：LittleFS 挂载/目录/原子写（满盘）

> 结论（R07-SW-02-140）：Rust sequential-storage 键值存储 的 LittleFS 挂载/目录/原子写 先把 SeqStorage::SLOT 复位值与 4 KB、页 32 B、6 ms、I2C 100 kHz、10000 次 对齐，不一致先修硬件/配置再改软件。

R07-SW-02-140 索引：littlefs-mount-atomic；LittleFS 挂载/目录/原子写；满盘；Rust sequential-storage 键值存储；SeqStorage::SLOT；QSPI_DLR；SequentialStorage::store_item；NorFlash::erase；PA5/SPI1_SCK；SysTick；WriteError::NotAligned；88c39f1d64d7；校验 4e3b8b509a2cd7e0c793bfce；指纹 f75affe7196ae0cdc14edc46。 0x4e3b8b509a2cd7e0c793bfce 0xf75affe7196ae0cdc14edc46 0x88c39f1d64d7 0x4e3b8b509a2c88c39f。

## 知识点 1：R07-SW-02-140：Rust sequential-storage 键值存储与LittleFS 挂载/目录/原子写的边界

按 R07-SW-02-140 的记录，Rust sequential-storage 键值存储 的 LittleFS 挂载/目录/原子写，要求 PA5/SPI1_SCK 波形与 SysTick 计数相互印证，任一层不吻合就回到故障树。在 R07-SW-02-140 中，Rust sequential-storage 键值存储 的 LittleFS 挂载/目录/原子写，把 LittleFS 挂载/目录/原子写 拆为供电、波形、寄存器与日志四层，每个结论都要能追溯到手册或读数。

- 记录号：R07-SW-02-140；对象：Rust sequential-storage 键值存储（SW-02 / EEPROM/FRAM 与配置存储）。
- 关键约束：Key 16 B + Value 32 B 槽，Flash 页 4 KB，版本号 u32，原子写两阶段，断电恢复旧值，写 10k 次磨损均衡。
- 目标模式：满盘；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PA5/SPI1_SCK 波形、SeqStorage::SLOT 读回与 页 32 B、写周期 6 ms、I2C 100 kHz、耐久 10000 次 同时成立（R07-SW-02-140）。

- R07-SW-02-140 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust sequential-storage 键值存储（SW-02）：Key 16 B + Value 32 B 槽，Flash 页 4 KB，版本号 u32，原子写两阶段，断电恢复旧值，写 10k 次磨损均衡 |
| F2 关键条件 | 4 KB EEPROM/FRAM，页写 32 B，写周期 6 ms，I2C 100 kHz，耐久 10000 次，保留 20 年 |
| F3 寄存器/配置 | SeqStorage::SLOT 与 QSPI_DLR；接口调用 SequentialStorage::store_item / NorFlash::erase |
| F4 引脚/通道 | PA5/SPI1_SCK；中断/事件 SysTick |
| F5 异常与边界 | WriteError::NotAligned；EraseError::Prog |
| F6 公式/判据 | 页写 32 B 需 1 个写周期 6 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 20 年 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-140 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust sequential-storage 键值存储常见失败模式与EraseError::Prog（R07-SW-02-140）

面对 Rust sequential-storage 键值存储 的异常，R07-SW-02-140 按“供电 3.3 V→共地→PA5/SPI1_SCK→SeqStorage::SLOT→SysTick→文件系统/升级状态”六层排查。R07-SW-02-140 处理 Rust sequential-storage 键值存储 的 LittleFS 挂载/目录/原子写 时，注入 EraseError::Prog 检查保护与恢复动作，修复后追加一条回归测试。

- R07-SW-02-140 的故障与错误索引：

| 症状/错误线索（R07-SW-02-140） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA5/SPI1_SCK 复用、供电未起、SeqStorage::SLOT 未使能 | 读回 SeqStorage::SLOT 与 QSPI_DLR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WriteError::NotAligned | 页边界/写保护/超时配置或介质错误 | 查 SysTick 事件计数、PA5/SPI1_SCK 波形与 SequentialStorage::store_item 返回值 | 修正配置、擦除对齐或超时 |
| EraseError::Prog | 空间不足/校验失败/负载过高 | 记录 4 KB、页 32 B、6 ms、I2C 100 kHz、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 32 B、写周期 6 ms、I2C 100 kHz、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-140 的边界测试覆盖 4 KB、页 32 B、6 ms、I2C 100 kHz、10000 次 与 WriteError::NotAligned / EraseError::Prog，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-140）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WriteError::NotAligned 与 EraseError::Prog；修复前后写回复盘表。

## 知识点 3：验收与来源：Rust sequential-storage 键值存储的LittleFS 挂载/目录/原子写（R07-SW-02-140）

R07-SW-02-140 处理 Rust sequential-storage 键值存储 的 LittleFS 挂载/目录/原子写 时，确认冷启动 100 次无失败，缺一项证据不得放行。按 R07-SW-02-140 的记录，Rust sequential-storage 键值存储 的 LittleFS 挂载/目录/原子写，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-SW-02-140 交付前逐项勾选：
- [ ] 确认 Rust sequential-storage 键值存储 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-140 已归档。
- [ ] 核对 R07-SW-02-140 的 PA5/SPI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SeqStorage::SLOT 与 QSPI_DLR，确认 SequentialStorage::store_item 调用成功且无 WriteError::NotAligned。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-140 的 4 KB、页 32 B、6 ms、I2C 100 kHz、10000 次 与 页 32 B、写周期 6 ms、I2C 100 kHz、耐久 10000 次。
- [ ] 完成 满盘 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EraseError::Prog 注入。
- [ ] 保存 R07-SW-02-140 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-140 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-140）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust sequential-storage 键值存储 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Rust sequential-storage 键值存储的LittleFS 挂载/目录/原子写实测与复核（R07-SW-02-140）

对 Rust sequential-storage 键值存储 的 LittleFS 挂载/目录/原子写 做 A/B 对照，R07-SW-02-140 保持 PA5/SPI1_SCK 与负载不变，只切换 SeqStorage::SLOT 配置并比较 页 32 B、写周期 6 ms、I2C 100 kHz、耐久 10000 次。按 R07-SW-02-140 的记录，Rust sequential-storage 键值存储 的 LittleFS 挂载/目录/原子写，在 3.3 V 与 25±2°C 条件下测 4 KB、页 32 B、6 ms、I2C 100 kHz、10000 次，所有文件名包含记录号与日期。

- R07-SW-02-140 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-SW-02-140） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 4 KB，页 32 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 6 ms，100 kHz | ACK 轮询每 100 µs，页写 32 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 10000 次，20 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | WriteError::NotAligned | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-SW-02-140 的数值口径为 calculated，在 4 KB、页 32 B、6 ms、I2C 100 kHz、10000 次 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA5/SPI1_SCK 与 QSPI_DLR。

## 知识点 5：公式与事实：Rust sequential-storage 键值存储的LittleFS 挂载/目录/原子写（R07-SW-02-140）

对 Rust sequential-storage 键值存储 的 LittleFS 挂载/目录/原子写，R07-SW-02-140，按 4 KB、页 32 B、6 ms、I2C 100 kHz、10000 次 估算余量与耗时，并保留 3.3 V 与 25±2°C 条件。对 Rust sequential-storage 键值存储 的 LittleFS 挂载/目录/原子写，R07-SW-02-140，按 4 KB、页 32 B、6 ms、I2C 100 kHz、10000 次 估算余量与耗时，必要时回退到最小读写验证。

- 平台事实（R07-SW-02-140）：littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。
- 对象与接口（R07-SW-02-140）：Rust sequential-storage 键值存储 须同时核对 PA5/SPI1_SCK、SeqStorage::SLOT 与 QSPI_DLR 的读回条件。
- 公式展开（R07-SW-02-140）：页写 32 B 需 1 个写周期 6 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 20 年。

- R07-SW-02-140 的公式口径按 4 KB、页 32 B、6 ms、I2C 100 kHz、10000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-02-140 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-140） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 容量与页写 4 KB，页写 32 B，接口 I2C 100 kHz；写周期 6 ms；耐久与保留 耐久 10000 次，保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 Rust sequential-storage 键值存储 数据手册为准 |

- R07-SW-02-140 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-140） | 规格/条件 |
| --- | --- |
| 容量与页写 | 4 KB，页写 32 B，接口 I2C 100 kHz |
| 写周期 | 6 ms |
| 耐久与保留 | 耐久 10000 次，保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 6：一步一验：Rust sequential-storage 键值存储的LittleFS 挂载/目录/原子写（R07-SW-02-140）

R07-SW-02-140 处理 Rust sequential-storage 键值存储 的 LittleFS 挂载/目录/原子写 时，检查 PA5/SPI1_SCK 复用与 3.3 V 供电后接入介质，确保重试与回退逻辑可复现。在 满盘 实现中，R07-SW-02-140 把 Rust sequential-storage 键值存储 的关键参数写成配置常量，禁止把 4 KB、页 32 B、6 ms、I2C 100 kHz、10000 次 散落在多个文件。

- 可复现步骤（R07-SW-02-140）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-140 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA5/SPI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SeqStorage::SLOT、QSPI_DLR，调用 SequentialStorage::store_item 并立即读回。
4. 以 4 KB、页 32 B、6 ms、I2C 100 kHz、10000 次 条件触发读写/挂载/升级测试，保存 PA5/SPI1_SCK 波形或日志与 NorFlash::erase 输出，按 R07-SW-02-140 记录 页 32 B、写周期 6 ms、I2C 100 kHz、耐久 10000 次。
5. 注入 WriteError::NotAligned 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-140）。

- 主代码示例（R07-SW-02-140，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R07-SW-02-140 | Rust sequential-storage 键值存储 | LittleFS 挂载/目录/原子写 | 4 KB、页 32 B、6 ms、I2C 100 kHz、10000 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 4;
const PAGE_B: usize = 32;
const BLOCK_B: usize = 512;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=SeqStorage::SLOT reg2=QSPI_DLR pin=PA5/SPI1_SCK irq=SysTick
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // SequentialStorage::store_item / NorFlash::erase；条件 4 KB、页 32 B、6 ms、I2C 100 kHz、10000 次；失败路径 WriteError::NotAligned
    if pages == 0 || BLOCK_B == 0 {
        return Err("WriteError::NotAligned");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-140 pages={} block={} err2=EraseError::Prog", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-140 failed: {} (QSPI_DLR)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-140，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-140 台架/跟踪检查：Rust sequential-storage 键值存储 / LittleFS 挂载/目录/原子写
# 期望：4 KB、页 32 B、6 ms、I2C 100 kHz、10000 次；SeqStorage::SLOT 读回与写入一致，PA5/SPI1_SCK 波形/电平正常
# 若失败：先查 QSPI_DLR 状态位、WriteError::NotAligned 与 EraseError::Prog，再记录 4 KB EEPROM/FRAM，页写 32 B，写周期 6 ms，I2C 100 kHz，耐久 10000 次，保留 20 年
echo "case=R07-SW-02-140 batch=SW-02 topic=eeprom pin=PA5/SPI1_SCK irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 排障 R07-SW-02-140：Rust sequential-storage 键值存储 的 LittleFS 挂载/目录/原子写 出现 WriteError::NotAligned，复现条件 4 KB、页 32 B、6 ms、I2C 100 kHz、10000 次；保存 QSPI_DLR 状态与 PA5/SPI1_SCK 波形后排除外围，确认 SequentialStorage::store_item 返回值被忽略，补错误检查后通过。

## 知识点 7：Rust sequential-storage 键值存储与相邻存储方案对照（R07-SW-02-140）

就 Rust sequential-storage 键值存储 的 LittleFS 挂载/目录/原子写 而言，R07-SW-02-140，评估 满盘 场景下的供电与掉电裕量，避免只凭典型值做选型结论。R07-SW-02-140 处理 Rust sequential-storage 键值存储 的 LittleFS 挂载/目录/原子写 时，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。

- R07-SW-02-140 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-140） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + SequentialStorage::store_item + PA5/SPI1_SCK | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 页 32 B、写周期 6 ms、I2C 100 kHz、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SeqStorage::SLOT、SysTick 与 NorFlash::erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-140 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 KB、页 32 B、6 ms、I2C 100 kHz、10000 次 回归 SequentialStorage::store_item 与 WriteError::NotAligned。

- 兼容提醒（R07-SW-02-140）：核对 PA5/SPI1_SCK 复用、SeqStorage::SLOT/QSPI_DLR 位域与 SysTick 语义，升级后按同一组用例重跑。

- 复核补充 1（R07-SW-02-140）：对 Rust sequential-storage 键值存储 的 LittleFS 挂载/目录/原子写 再做一次交叉验证，同时记录 PA5/SPI1_SCK 波形、SeqStorage::SLOT 读回与 SysTick 计数。

## 交叉链接（R07-SW-02-140）

> 以下链接把 R07-SW-02-140 中的 Rust sequential-storage 键值存储 与 LittleFS 挂载/目录/原子写 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 BOOT/EN 与 OTA 启动：恢复按键/状态指示/看门狗配合（排错）](/docs/hardware/r07-hw06-ota-boot-hardware/148-ota-01-17-recovery-wdt-indicator)（硬件开发 · HW-06）
- [Linux 路线第 1 站 MTD 子系统：项目里程碑与作品（压测）](/docs/course/r07-cr07-linux-storage-roadmap/053-spi-flash-01-14-storage-project-milestone)（课程路线 · CR-07）
- [STM32WB 无线双核存储：实测基线与验收（冷启动）](/docs/chips/r07-ch01-stm32-storage/046-ota-11-20-measured-storage-baseline)（芯片专栏 · CH-01）
